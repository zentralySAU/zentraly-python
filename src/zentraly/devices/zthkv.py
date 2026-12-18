"""Commands for the Zentraly ZTHKV."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZthkvCommands(AttributeCommands):
    """Attributes supported by ZTHKV."""

    validation_attribute = Attribute(
        "identity.reachable", 65006, 101, decode_as="boolean"
    )
    attributes = (
        RESET,
        Attribute(
            "binary_sensor.valve_state.1", 65006, 101, decode_as="boolean", channel=1
        ),
        Attribute(
            "binary_sensor.valve_state.2", 65006, 102, decode_as="boolean", channel=2
        ),
        Attribute(
            "number.valve_delay",
            65006,
            1,
            access=Access.READ_WRITE,
            bounds=(0, 10, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "switch.valve_reversal_enable.1",
            65006,
            111,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=1,
        ),
        Attribute(
            "switch.valve_reversal_enable.2",
            65006,
            112,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=2,
        ),
    )
