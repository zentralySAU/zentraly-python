"""Addressed attributes for devices with independently reported functions."""

from dataclasses import dataclass
from enum import Enum
from math import isclose, isfinite
from typing import Any

from .base import ZentralyDeviceCommands
from .common import ZentralyCommonCommands as Common
from .protocol import DataType

type Value = bool | int | float | str
type Address = tuple[int, int, int]


class Access(Enum):
    """Ways a model can interact with an attribute."""

    READ = "read"
    WRITE = "write"
    READ_WRITE = "read_write"
    READ_ZCL = "read_zcl"
    REPORT = "report"


@dataclass(frozen=True, slots=True)
class Attribute:
    """One logical capability at a physical protocol address."""

    key: str
    cluster: int
    attribute_id: int
    endpoint: int = 1
    data_type: DataType = DataType.INT16
    access: Access = Access.READ
    scale: int = 1
    decode_as: str = "integer"
    bounds: tuple[float, float, float] | None = None
    options: tuple[tuple[int, str], ...] = ()
    read_only_options: frozenset[str] = frozenset()
    requires: tuple[str, tuple[Value, ...]] | None = None
    direct_only: bool = False
    category: str | None = None
    unit: str | None = None
    device_class: str | None = None
    channel: int | None = None
    bit: int | None = None
    inverted: bool = False
    effects: tuple[tuple[str, Value], ...] = ()
    confirm_from_device: bool = False

    @property
    def address(self) -> Address:
        """Return endpoint, cluster and attribute ID."""
        return self.endpoint, self.cluster, self.attribute_id

    @property
    def platform(self) -> str:
        """Return the capability family."""
        return self.key.split(".", 1)[0]

    @property
    def capability(self) -> str:
        """Return the capability name, without its logical channel suffix."""
        return self.key.split(".")[1]

    @property
    def readable(self) -> bool:
        """Return whether a read request is supported."""
        return self.access in (Access.READ, Access.READ_WRITE, Access.READ_ZCL)

    @property
    def writable(self) -> bool:
        """Return whether an action is supported."""
        return self.access in (Access.WRITE, Access.READ_WRITE, Access.READ_ZCL)

    def decode(self, raw: object) -> Value:
        """Interpret a value from either a read response or a report."""
        if self.data_type is DataType.CHAR_STRING:
            if isinstance(raw, str) and raw:
                return raw
            raise ValueError("Expected nonempty text")
        if type(raw) is not int:
            raise ValueError("Expected integer attribute")
        if self.bit is not None:
            return bool(raw & (1 << self.bit)) != self.inverted
        if self.options:
            try:
                return dict(self.options)[raw]
            except KeyError as err:
                raise ValueError("Unknown attribute option") from err
        if self.decode_as == "boolean":
            if raw not in (0, 1):
                raise ValueError("Expected a binary attribute")
            return bool(raw)
        if self.decode_as == "level":
            return Common.parse_on_off_level(raw)
        if self.decode_as == "battery":
            if not 0 <= raw <= 100 * self.scale:
                raise ValueError("Battery level outside its range")
            return (raw + self.scale // 2) // self.scale
        if self.decode_as in ("timer", "timer_off"):
            if raw < 0 or (not raw and self.decode_as == "timer_off"):
                raise ValueError("Invalid timer value")
            return (raw & ~1) // 60 if self.decode_as == "timer" else raw // 60
        if (
            self.bounds is not None
            and self.decode_as == "percentage"
            and not 0 <= raw <= 100
        ):
            raise ValueError("Percentage outside its range")
        return raw if self.scale == 1 else raw / self.scale

    def encode(self, value: Value) -> int:
        """Validate and encode a write value."""
        if self.options:
            if not isinstance(value, str) or value in self.read_only_options:
                raise ValueError("Read-only option")
            try:
                return {name: raw for raw, name in self.options}[value]
            except KeyError as err:
                raise ValueError("Unsupported option") from err
        if self.decode_as in ("boolean", "level"):
            if type(value) is not bool:
                raise ValueError("Expected a boolean value")
            return int(value)
        if (
            isinstance(value, bool)
            or not isinstance(value, (float, int))
            or not isfinite(value)
        ):
            raise ValueError("Expected a finite number")
        if self.bounds is not None:
            minimum, maximum, step = self.bounds
            steps = (value - minimum) / step
            if not minimum <= value <= maximum or not isclose(
                steps, round(steps), abs_tol=1e-7, rel_tol=0
            ):
                raise ValueError("Value outside the supported range or step")
        return round(
            value * (60 if self.decode_as in ("timer", "timer_off") else self.scale)
        )

    def build_read(self, rid: int, mac: str) -> dict[str, Any]:
        """Build a read for this attribute."""
        return Common.build_read_attr(
            rid,
            mac,
            self.cluster,
            self.endpoint,
            [{"id": self.attribute_id, "type": self.data_type}],
        )

    def parse_read(self, response: dict[str, Any], rid: int) -> object:
        """Return the reported wire value of the requested attribute."""
        for item in Common.parse_read_attr_response(response, rid):
            if (
                isinstance(item, dict)
                and item.get("id") == self.attribute_id
                and "val" in item
            ):
                return item["val"]
        raise ValueError("Missing requested attribute")

    def build_write(self, rid: int, mac: str, raw: int) -> dict[str, Any]:
        """Build a write using the model's declared command type."""
        if self.access is Access.READ_ZCL:
            return Common.build_zcl_command(rid, mac, self.cluster, self.endpoint, raw)
        return Common.build_write_attr(
            rid,
            mac,
            self.cluster,
            self.endpoint,
            [{"id": self.attribute_id, "type": self.data_type, "val": raw}],
        )


MAC = Attribute("identity.mac", 65000, 20, data_type=DataType.CHAR_STRING)
FIRMWARE = Attribute("identity.firmware", 65000, 2, data_type=DataType.CHAR_STRING)
HARDWARE = Attribute("identity.hardware", 65000, 3, data_type=DataType.CHAR_STRING)
RESET = Attribute(
    "button.reset_device", 65000, 12, access=Access.WRITE, category="config"
)


class AttributeCommands(ZentralyDeviceCommands):
    """Per-model commands defined by addressed capabilities."""

    attributes: tuple[Attribute, ...] = ()
    validation_attribute: Attribute | None = None
    child_validation_requires_read = True
    reads_device_info = True
    profile_key: str | None = None
    timer_power_key: str | None = None
    timer_mode_key: str | None = None
    climate_setpoint_key: str | None = None

    def get_mac_command(self, rid: int) -> dict[str, Any]:
        """Build the standard direct identity read."""
        return MAC.build_read(rid, "")

    def parse_mac_response(self, response: dict[str, Any], expected_rid: int) -> str:
        """Read the device MAC from the identity response."""
        return self._parse_text(MAC, response, expected_rid)

    def build_validation_command(self, rid: int, mac: str) -> dict[str, Any]:
        """Use the reachability check selected by this model."""
        if self.validation_attribute is None:
            return super().build_validation_command(rid, mac)
        return self.validation_attribute.build_read(rid, mac)

    def parse_validation_response(
        self, response: dict[str, Any], expected_rid: int
    ) -> None:
        """Accept only a valid value for the selected reachability attribute."""
        if self.validation_attribute is None:
            return super().parse_validation_response(response, expected_rid)
        self.validation_attribute.decode(
            self.validation_attribute.parse_read(response, expected_rid)
        )

    def build_read_firmware_version(self, rid: int, mac: str) -> dict[str, Any]:
        """Build a firmware version read."""
        return FIRMWARE.build_read(rid, mac)

    def parse_firmware_version_response(
        self, response: dict[str, Any], expected_rid: int
    ) -> str:
        """Parse a firmware version read."""
        return self._parse_text(FIRMWARE, response, expected_rid)

    def build_read_hardware_version(self, rid: int, mac: str) -> dict[str, Any]:
        """Build a hardware version read."""
        return HARDWARE.build_read(rid, mac)

    def parse_hardware_version_response(
        self, response: dict[str, Any], expected_rid: int
    ) -> str:
        """Parse a hardware version read."""
        return self._parse_text(HARDWARE, response, expected_rid)

    @staticmethod
    def _parse_text(attribute: Attribute, response: dict[str, Any], rid: int) -> str:
        return str(attribute.decode(attribute.parse_read(response, rid)))
