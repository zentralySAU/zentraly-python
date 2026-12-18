"""Commands for the Zentraly ZTCCZ."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZtcczCommands(AttributeCommands):
    """Attributes supported by ZTCCZ."""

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
            "select.config_boiler_output.1",
            65532,
            1,
            access=Access.READ_WRITE,
            options=((0, "disabled"), (1, "enabled")),
            category="config",
            channel=1,
        ),
        Attribute(
            "select.config_boiler_output.2",
            65532,
            2,
            access=Access.READ_WRITE,
            options=((0, "disabled"), (1, "enabled")),
            category="config",
            channel=2,
        ),
        Attribute(
            "select.config_boiler_output.3",
            65532,
            3,
            access=Access.READ_WRITE,
            options=((0, "disabled"), (1, "enabled")),
            category="config",
            channel=3,
        ),
        Attribute(
            "select.config_boiler_output.4",
            65532,
            4,
            access=Access.READ_WRITE,
            options=((0, "disabled"), (1, "enabled")),
            category="config",
            channel=4,
        ),
        Attribute(
            "sensor.life_time",
            65532,
            5,
            category="diagnostic",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "sensor.output_time.1",
            65532,
            6,
            category="diagnostic",
            unit="min",
            device_class="duration",
            channel=1,
        ),
        Attribute(
            "sensor.output_time.2",
            65532,
            7,
            category="diagnostic",
            unit="min",
            device_class="duration",
            channel=2,
        ),
        Attribute(
            "sensor.output_time.3",
            65532,
            8,
            category="diagnostic",
            unit="min",
            device_class="duration",
            channel=3,
        ),
        Attribute(
            "sensor.output_time.4",
            65532,
            9,
            category="diagnostic",
            unit="min",
            device_class="duration",
            channel=4,
        ),
        Attribute(
            "binary_sensor.output_state.1", 65532, 10, decode_as="boolean", channel=1
        ),
        Attribute(
            "binary_sensor.output_state.2", 65532, 11, decode_as="boolean", channel=2
        ),
        Attribute(
            "binary_sensor.output_state.3", 65532, 12, decode_as="boolean", channel=3
        ),
        Attribute(
            "binary_sensor.output_state.4", 65532, 13, decode_as="boolean", channel=4
        ),
        Attribute(
            "sensor.target_temperature",
            65532,
            14,
            scale=100,
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "number.target_temperature",
            65532,
            14,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(40, 90, 1),
            category="config",
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "sensor.supply_temperature",
            65532,
            18,
            scale=100,
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "sensor.return_temperature",
            65532,
            19,
            scale=100,
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "number.delta_temperature",
            65532,
            22,
            access=Access.READ_WRITE,
            bounds=(1, 20, 1),
            category="config",
            unit="°C",
            device_class="temperature_delta",
        ),
        Attribute(
            "number.turn_on_delay",
            65532,
            23,
            access=Access.READ_WRITE,
            bounds=(1, 20, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "number.protection_temperature",
            65532,
            24,
            access=Access.READ_WRITE,
            bounds=(40, 90, 1),
            category="config",
            unit="°C",
            device_class="temperature",
        ),
    )
