"""Commands for the Zentraly ZTWKV."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZtwkvCommands(AttributeCommands):
    """Attributes supported by ZTWKV."""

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
            "light.power",
            65006,
            0,
            access=Access.READ_ZCL,
            decode_as="level",
            effects=(("select.operation_mode", "manual"),),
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
            "switch.timer_off_enable",
            65006,
            50,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute(
            "number.timer_off",
            65006,
            51,
            access=Access.READ_WRITE,
            decode_as="timer_off",
            bounds=(1, 30, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "light.brightness",
            65006,
            32,
            access=Access.READ_WRITE,
            decode_as="percentage",
            bounds=(0, 100, 1),
            effects=(("select.operation_mode", "manual"), ("light.power", True)),
        ),
        Attribute(
            "number.minimum_brightness",
            65006,
            33,
            access=Access.READ_WRITE,
            bounds=(1, 80, 1),
            category="config",
            unit="%",
        ),
    )
