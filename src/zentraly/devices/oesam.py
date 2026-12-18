"""Commands for the Zentraly OESAM."""

from ..commands.attributes import Access, Attribute, AttributeCommands


class OesamCommands(AttributeCommands):
    """Attributes supported by OESAM."""

    child_validation_requires_read = False
    reads_device_info = False
    attributes = (
        Attribute(
            "binary_sensor.door_open",
            61184,
            1,
            access=Access.REPORT,
            decode_as="boolean",
            device_class="opening",
        ),
        Attribute(
            "sensor.battery_level",
            61184,
            2,
            access=Access.REPORT,
            decode_as="battery",
            category="diagnostic",
            unit="%",
            device_class="battery",
        ),
    )
