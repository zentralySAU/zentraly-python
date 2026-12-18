"""Commands for the Zentraly ZTWKR."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZtwkrCommands(AttributeCommands):
    """Attributes supported by ZTWKR."""

    attributes = (
        RESET,
        Attribute(
            "sensor.wifi_signal_power",
            65534,
            100,
            category="diagnostic",
            unit="dBm",
            device_class="signal_strength",
        ),
        Attribute(
            "cover.power",
            65006,
            0,
            access=Access.READ_WRITE,
            options=((0, "opening"), (1, "stopped"), (2, "closing")),
            unit="W",
            device_class="power",
            effects=(("select.operation_mode", "manual"),),
            confirm_from_device=True,
        ),
        Attribute(
            "select.operation_mode",
            65006,
            28,
            access=Access.READ_WRITE,
            options=((1, "manual"), (2, "auto")),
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
            "cover.position",
            65006,
            1,
            access=Access.READ_WRITE,
            decode_as="percentage",
            bounds=(0, 100, 1),
            effects=(("select.operation_mode", "manual"),),
            confirm_from_device=True,
        ),
        Attribute(
            "switch.reverse_direction",
            65513,
            34,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
    )
