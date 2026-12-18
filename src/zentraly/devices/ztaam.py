"""Commands for the Zentraly ZTAAM."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZtaamCommands(AttributeCommands):
    """Attributes supported by ZTAAM."""

    validation_attribute = Attribute(
        "identity.reachable", 65006, 444, decode_as="boolean"
    )
    attributes = (
        RESET,
        Attribute(
            "switch.always_on_led",
            65006,
            444,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
    )
