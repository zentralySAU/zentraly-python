"""Commands for the Zentraly ZTTRV."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands

_THERMOSTAT_MODES = ("off", "manual", "auto", "away", "comfort", "antifreeze", "on")


class ZttrvCommands(AttributeCommands):
    """Attributes supported by ZTTRV."""

    validation_attribute = Attribute("identity.reachable", 65006, 0, decode_as="level")
    profile_key = "climate.operation_mode"
    climate_setpoint_key = "climate.target_temperature"
    attributes = (
        RESET,
        Attribute(
            "climate.local_temperature",
            65513,
            0,
            scale=100,
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "climate.heat_demand",
            65513,
            6,
            decode_as="boolean",
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
        ),
        Attribute(
            "valve.valve_state",
            65513,
            6,
            decode_as="boolean",
            requires=("climate.operation_mode", ("slave",)),
        ),
        Attribute(
            "number.away_temperature",
            65513,
            17,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(5, 30, 1),
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            category="config",
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "climate.target_temperature",
            65513,
            18,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(5, 30, 0.5),
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "climate.operation_mode",
            65513,
            28,
            access=Access.READ_WRITE,
            options=(
                (0, "off"),
                (1, "manual"),
                (2, "auto"),
                (3, "away"),
                (4, "slave"),
                (6, "comfort"),
                (7, "antifreeze"),
                (8, "on"),
            ),
            read_only_options=frozenset(("slave",)),
        ),
        Attribute(
            "switch.child_lock",
            65513,
            90,
            access=Access.READ_WRITE,
            decode_as="boolean",
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            category="config",
        ),
        Attribute(
            "number.temperature_offset",
            65513,
            16,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(-6, 6, 0.1),
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            category="config",
            unit="°C",
            device_class="temperature_delta",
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
        Attribute(
            "number.antifreeze_temperature",
            65513,
            19,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(5, 30, 1),
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            category="config",
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "number.comfort_temperature",
            65513,
            15,
            access=Access.READ_WRITE,
            scale=100,
            bounds=(5, 30, 1),
            requires=(
                "climate.operation_mode",
                _THERMOSTAT_MODES,
            ),
            category="config",
            unit="°C",
            device_class="temperature",
        ),
        Attribute(
            "select.display_orientation",
            65513,
            103,
            access=Access.READ_WRITE,
            options=((0, "normal"), (1, "inverted")),
            category="config",
        ),
        Attribute(
            "select.motor_thrust",
            65513,
            104,
            access=Access.READ_WRITE,
            options=((0, "low"), (1, "medium"), (2, "high")),
            category="config",
        ),
    )
