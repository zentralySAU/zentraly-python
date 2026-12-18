"""High-level state and actions for addressed Zentraly capabilities."""

import asyncio
from collections import defaultdict
from collections.abc import Callable, Coroutine, Iterable
from typing import Any

from .client import CommandResult
from .commands.attributes import Access, Address, Attribute, AttributeCommands, Value
from .commands.common import ZentralyCommonCommands as Common
from .device import ZentralyDevice
from .exceptions import (
    ZentralyApiError,
    ZentralyInvalidResponseError,
    ZentralyValidationError,
)


class ZentralyAttributeApi:
    """Read and control a model's logical fields without exposing wire messages."""

    def __init__(
        self, device: ZentralyDevice, commands: AttributeCommands, *, direct: bool
    ) -> None:
        self.device = device
        self.commands = commands
        self.fields = {
            field.key: field
            for field in commands.attributes
            if direct or not field.direct_only
        }
        self.values: dict[str, Value] = {}
        self._by_address: dict[Address, list[Attribute]] = defaultdict(list)
        for field in self.fields.values():
            self._by_address[field.address].append(field)
        self._revisions: dict[Address, int] = defaultdict(int)
        self._observers: set[Callable[[], None]] = set()
        self.prerequisites = frozenset(
            field.requires[0]
            for field in self.fields.values()
            if field.requires is not None
        )
        self._remove_report_listener: Callable[[], None] | None = None
        self._remove_connection_listener: Callable[[], None] | None = None
        self._write_lock = asyncio.Lock()
        self._pending: dict[
            asyncio.Task[CommandResult | None], tuple[Attribute, bool]
        ] = {}

    def subscribe(self, callback: Callable[[], None]) -> Callable[[], None]:
        """Subscribe to coherent changes after the whole incoming report is applied."""
        if not self._observers:
            self._remove_report_listener = self.device.add_report_listener(self._report)
            self._remove_connection_listener = (
                self.device.add_connection_state_listener(self._connection)
            )
        self._observers.add(callback)

        def unsubscribe() -> None:
            self._observers.discard(callback)
            if not self._observers:
                if self._remove_report_listener:
                    self._remove_report_listener()
                    self._remove_report_listener = None
                if self._remove_connection_listener:
                    self._remove_connection_listener()
                    self._remove_connection_listener = None

        return unsubscribe

    def enabled(self, field: Attribute) -> bool:
        """Return whether the model's current state allows this capability."""
        if field.requires is None:
            return True
        key, choices = field.requires
        return self.values.get(key) in choices

    def _write_allowed(self, field: Attribute) -> bool:
        if not field.writable or not self.enabled(field):
            return False
        if field.key == self.commands.profile_key:
            return self.values.get(field.key) not in (None, "slave")
        return True

    async def _execute(
        self,
        field: Attribute,
        operation: Coroutine[Any, Any, CommandResult | None],
        *,
        write: bool = False,
    ) -> CommandResult | None:
        task = asyncio.create_task(operation)
        self._pending[task] = (field, write)
        try:
            return await task
        except asyncio.CancelledError:
            current = asyncio.current_task()
            if current is not None and current.cancelling():
                raise
            if write:
                raise ZentralyValidationError(
                    "The mode changed before the action completed"
                ) from None
            return None
        finally:
            self._pending.pop(task, None)

    def _publish(self) -> None:
        for task, (field, write) in self._pending.items():
            allowed = self._write_allowed(field) if write else self.enabled(field)
            if not allowed or not self.device.connected:
                task.cancel()
        for observer in tuple(self._observers):
            observer()

    def _connection(self, connected: bool) -> None:
        if not connected:
            self.values.clear()
            for address in self._revisions:
                self._revisions[address] += 1
            self._publish()

    def _apply(self, address: Address, raw: object) -> bool:
        changed = False
        for field in self._by_address.get(address, ()):
            try:
                value = field.decode(raw)
            except ValueError:
                continue
            self.values[field.key] = value
            changed = True
        if changed:
            self._revisions[address] += 1
        return changed

    def _report(self, entries: list[dict[str, Any]]) -> None:
        changed = False
        for entry in entries:
            ep, cluster, attr = entry.get("ep"), entry.get("cluster"), entry.get("id")
            if type(ep) is int and type(cluster) is int and type(attr) is int:
                changed |= self._apply((ep, cluster, attr), entry.get("val"))
        if changed:
            self.device.mark_report_received()
            self._publish()

    async def _read(self, field: Attribute) -> Value | None:
        if not self.device.connected or not field.readable or not self.enabled(field):
            return None
        revision = self._revisions[field.address]
        try:
            result = await self._execute(
                field,
                self.device.async_execute_command(
                    lambda rid: field.build_read(rid, self.device.mac)
                ),
            )
            if result is None:
                return None
            rid, response = result
            raw = field.parse_read(response, rid)
            value = field.decode(raw)
        except ZentralyApiError, TypeError, ValueError:
            return None
        if revision != self._revisions[field.address] or not self.enabled(field):
            return self.values.get(field.key)
        if self._apply(field.address, raw):
            self._publish()
        return value

    async def _read_group(self, fields: Iterable[Attribute]) -> None:
        reads = {
            field.address: field
            for field in fields
            if field.readable and self.enabled(field)
        }
        async with asyncio.TaskGroup() as group:
            for field in reads.values():
                group.create_task(self._read(field))

    async def refresh(self, *, read_prerequisites: bool = True) -> None:
        """Read enabled fields once per wire address, after their prerequisites."""
        if read_prerequisites:
            await self._read_group(self.fields[key] for key in self.prerequisites)
        await self._read_group(
            field
            for field in self.fields.values()
            if field.key not in self.prerequisites
        )

    async def _write(
        self, field: Attribute, value: Value, *, raw: int | None = None
    ) -> None:
        if not self._write_allowed(field):
            raise ZentralyValidationError(
                "Capability is not writable in the current mode"
            )
        revision = self._revisions[field.address]
        effects = {
            key: self._revisions[self.fields[key].address]
            for key, _ in field.effects
            if key in self.fields
        }

        def build(rid: int) -> dict[str, Any]:
            if not self._write_allowed(field):
                raise ValueError("Capability is not writable in the current mode")
            return field.build_write(
                rid, self.device.mac, field.encode(value) if raw is None else raw
            )

        result = await self._execute(
            field, self.device.async_execute_action_command(build), write=True
        )
        if result is None:
            raise ZentralyInvalidResponseError("Missing write response")
        rid, response = result
        parser = (
            Common.parse_zcl_command_response
            if field.access is Access.READ_ZCL
            else Common.parse_write_attr_response
        )
        try:
            parser(response, rid)
        except (TypeError, ValueError) as err:
            raise ZentralyInvalidResponseError("Unexpected write response") from err
        if not self._write_allowed(field) or revision != self._revisions[field.address]:
            return
        if (
            field.readable
            and field.decode_as != "timer"
            and not field.confirm_from_device
        ):
            if field.access is Access.READ_ZCL or field.decode_as == "timer_off":
                self.values[field.key] = value
                self._revisions[field.address] += 1
            else:
                self._apply(field.address, field.encode(value) if raw is None else raw)
        for key, effect in field.effects:
            if key in effects:
                address = self.fields[key].address
                if self._revisions[address] == effects[key]:
                    self.values[key] = effect
                    self._revisions[address] += 1
        self._publish()

    async def write(self, key: str, value: Value) -> None:
        """Apply a confirmed action and any model-defined consequences."""
        if key not in self.fields:
            raise ZentralyValidationError("Unsupported capability")
        field = self.fields[key]
        async with self._write_lock:
            if field.decode_as == "timer":
                await self._write_timer(field, value)
                return
            await self._write(field, value)
            if key == self.commands.climate_setpoint_key:
                mode = self.commands.profile_key
                if mode is not None:
                    await self._write(self.fields[mode], "manual")

    async def _write_timer(self, field: Attribute, value: Value) -> None:
        power_key, mode_key = (
            self.commands.timer_power_key,
            self.commands.timer_mode_key,
        )
        if power_key is None or mode_key is None:
            raise ZentralyValidationError("Timer has no associated output")
        try:
            seconds = field.encode(value)
        except ValueError as err:
            raise ZentralyValidationError("Invalid timer duration") from err
        power = await self._read(self.fields[power_key])
        if not isinstance(power, bool):
            raise ZentralyInvalidResponseError(
                "Unable to read output before setting timer"
            )
        revision = self._revisions[field.address]
        await self._write(field, value, raw=seconds | int(not power))
        await self._write(self.fields[mode_key], "timer", raw=9)
        if revision == self._revisions[field.address]:
            self.values[field.key] = value
            self._revisions[field.address] += 1
            self._publish()
