"""Commands for the Zentraly OESAO."""

from ..commands.attributes import Access, Attribute, AttributeCommands


class OesaoCommands(AttributeCommands):
    """Attributes supported by OESAO."""

    child_validation_requires_read = False
    reads_device_info = False
    attributes = (
        Attribute(
            "binary_sensor.water_detected",
            61184,
            1,
            access=Access.REPORT,
            decode_as="boolean",
            bit=0,
            device_class="moisture",
        ),
        Attribute(
            "sensor.battery_level",
            1,
            33,
            access=Access.REPORT,
            decode_as="battery",
            scale=2,
            category="diagnostic",
            unit="%",
            device_class="battery",
        ),
    )
