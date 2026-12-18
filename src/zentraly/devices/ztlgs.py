"""Commands for the Zentraly ZTLGS."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands
from ..commands.protocol import DataType


class ZtlgsCommands(AttributeCommands):
    """Attributes supported by ZTLGS."""

    validation_attribute = Attribute(
        "identity.reachable", 65006, 0, decode_as="boolean"
    )
    timer_mode_key = "select.operation_mode"
    timer_power_key = "valve.valve_state"
    attributes = (
        RESET,
        Attribute(
            "valve.valve_state",
            65006,
            0,
            access=Access.READ_WRITE,
            decode_as="boolean",
            effects=(("select.operation_mode", "manual"),),
        ),
        Attribute(
            "number.timer",
            65006,
            9,
            data_type=DataType.INT32,
            access=Access.READ_WRITE,
            decode_as="timer",
            bounds=(1, 1440, 1),
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "select.operation_mode",
            65006,
            28,
            access=Access.READ_WRITE,
            options=((1, "manual"), (2, "auto"), (9, "timer")),
            read_only_options=frozenset(("timer",)),
        ),
        Attribute(
            "switch.return_to_crono",
            65006,
            29,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute(
            "switch.automatic_valve_closure",
            65006,
            10,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute(
            "number.automatic_valve_closure_time",
            65006,
            11,
            access=Access.READ_WRITE,
            bounds=(1, 60, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "sensor.daily_water_usage",
            65006,
            13000,
            data_type=DataType.INT32,
            unit="L",
            device_class="water",
        ),
        Attribute(
            "sensor.monthly_water_usage",
            65006,
            13001,
            data_type=DataType.INT32,
            unit="L",
            device_class="water",
        ),
        Attribute(
            "switch.child_lock",
            65513,
            90,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute(
            "sensor.battery_level",
            65513,
            1000,
            decode_as="battery",
            category="diagnostic",
            unit="%",
            device_class="battery",
        ),
    )
