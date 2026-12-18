"""Commands for the Zentraly ZTHKA."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZthkaCommands(AttributeCommands):
    """Attributes supported by ZTHKA."""

    validation_attribute = Attribute(
        "identity.reachable", 65006, 0, decode_as="boolean"
    )
    attributes = (
        RESET,
        Attribute("binary_sensor.valve_state", 65006, 0, decode_as="boolean"),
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
    )
