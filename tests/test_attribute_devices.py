"""Verify new device policies and transitions at the library boundary."""

import asyncio
from collections.abc import Callable
from typing import Any
from unittest.mock import AsyncMock, patch

import pytest

from zentraly import ZentralyApi, ZentralyAttributeApi, create_device
from zentraly.commands.attributes import AttributeCommands
from zentraly.exceptions import ZentralyConnectionError, ZentralyValidationError

MAC = "1122334455667788"


def _gateway() -> ZentralyApi:
    api = ZentralyApi("192.168.1.42", 80, "ABC123", "ZTHG20100000001")
    api._set_connected(True)
    return api


@pytest.mark.parametrize(
    ("model", "attr"),
    [
        pytest.param("ZTHKV", 101, id="first-zone-state"),
        pytest.param("ZTAAM", 444, id="repeater-led"),
        pytest.param("ZTHKD", 0, id="first-relay"),
        pytest.param("ZTLGS", 0, id="valve-state"),
    ],
)
async def test_child_probe_is_defined_by_its_model(model: str, attr: int) -> None:
    """Use the model's read and accept a valid off state as proof of reachability."""
    api = _gateway()
    captured = []

    async def respond(
        builder: Callable[[int], dict[str, Any]],
    ) -> tuple[int, dict[str, Any]]:
        captured.append(builder(1))
        return 1, {
            "cmd": "readAttr",
            "rid": 1,
            "status": 200,
            "attrs": [{"id": attr, "val": 0}],
        }

    with patch.object(api._connection, "async_send_command", side_effect=respond):
        await api.async_validate_child_device(model + "0100000001", MAC)
    assert captured == [
        {
            "cmd": "readAttr",
            "rid": 1,
            "mac": MAC,
            "cluster": 65006,
            "ep": 1,
            "attrs": [{"id": attr, "type": 41}],
        }
    ]


@pytest.mark.parametrize("model", ["OESAO", "OESAM"])
async def test_report_only_child_still_requires_connected_gateway(model: str) -> None:
    """Skip the probe without allowing an offline gateway or version reads."""
    api = _gateway()
    child_id = model + "0100000001"
    with patch.object(
        api._connection, "async_send_command", new_callable=AsyncMock
    ) as send:
        await api.async_validate_child_device(child_id, MAC)
        device = create_device(api, child_id, MAC)
        assert not device.supports_periodic_polling
        assert not device.supports_device_info
        await device.async_get_device_info()
        send.assert_not_awaited()
        api._set_connected(False)
        with pytest.raises(ZentralyConnectionError):
            await api.async_validate_child_device(child_id, MAC)


async def test_slave_report_cancels_a_pending_write_and_keeps_reports() -> None:
    """Invalidate a queued action when mode changes and retain the reported value."""
    api = _gateway()
    device = create_device(api, "ZTTRV0100000001", MAC)
    assert isinstance(device.commands, AttributeCommands)
    attributes = ZentralyAttributeApi(device, device.commands, direct=False)
    unsubscribe = attributes.subscribe(lambda: None)
    started = asyncio.Event()

    def report_mode(value: int) -> None:
        api._handle_report(
            {
                "cmd": "report",
                "data": [
                    {"mac": MAC, "cluster": 65513, "ep": 1, "id": 28, "val": value},
                    {"mac": MAC, "cluster": 65513, "ep": 1, "id": 18, "val": 2250},
                ],
            }
        )

    async def waiting(builder: Callable[[int], dict[str, Any]]) -> None:
        builder(1)
        started.set()
        await asyncio.Future()

    report_mode(1)
    with patch.object(api, "async_execute_command", side_effect=waiting):
        task = asyncio.create_task(attributes.write("climate.target_temperature", 20))
        await started.wait()
        report_mode(4)
        with pytest.raises(ZentralyValidationError):
            await task
        with pytest.raises(ZentralyValidationError):
            await attributes.write("climate.operation_mode", "manual")
    assert attributes.values["climate.target_temperature"] == 22.5
    unsubscribe()
