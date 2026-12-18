"""Commands for the Zentraly ZTMTZ."""

from ..commands.attributes import RESET, Access, Attribute, AttributeCommands


class ZtmtzCommands(AttributeCommands):
    """Attributes supported by ZTMTZ."""

    validation_attribute = Attribute("identity.reachable", 65006, 0, decode_as="level")
    attributes = (
        RESET,
        Attribute("binary_sensor.boiler_on", 65006, 0, decode_as="level"),
        Attribute(
            "number.boiler_ignition_delay",
            65006,
            10,
            access=Access.READ_WRITE,
            bounds=(0, 10, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "number.boiler_shutdown_delay",
            65006,
            11,
            access=Access.READ_WRITE,
            bounds=(0, 10, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "switch.boiler_reversal_enable",
            65006,
            15,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute("binary_sensor.pump_on", 65006, 400, decode_as="level"),
        Attribute(
            "number.pump_ignition_delay",
            65006,
            410,
            access=Access.READ_WRITE,
            bounds=(0, 10, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "number.pump_shutdown_delay",
            65006,
            411,
            access=Access.READ_WRITE,
            bounds=(0, 10, 1),
            category="config",
            unit="min",
            device_class="duration",
        ),
        Attribute(
            "switch.pump_reversal_enable",
            65006,
            415,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
        ),
        Attribute(
            "binary_sensor.valve_state.1", 65006, 101, decode_as="boolean", channel=1
        ),
        Attribute(
            "binary_sensor.valve_state.2", 65006, 102, decode_as="boolean", channel=2
        ),
        Attribute(
            "binary_sensor.valve_state.3", 65006, 103, decode_as="boolean", channel=3
        ),
        Attribute(
            "binary_sensor.valve_state.4", 65006, 104, decode_as="boolean", channel=4
        ),
        Attribute(
            "binary_sensor.valve_state.5", 65006, 105, decode_as="boolean", channel=5
        ),
        Attribute(
            "binary_sensor.valve_state.6", 65006, 106, decode_as="boolean", channel=6
        ),
        Attribute(
            "switch.valve_reversal_enable.1",
            65006,
            1115,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=1,
        ),
        Attribute(
            "switch.valve_reversal_enable.2",
            65006,
            1215,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=2,
        ),
        Attribute(
            "switch.valve_reversal_enable.3",
            65006,
            1315,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=3,
        ),
        Attribute(
            "switch.valve_reversal_enable.4",
            65006,
            1415,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=4,
        ),
        Attribute(
            "switch.valve_reversal_enable.5",
            65006,
            1515,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=5,
        ),
        Attribute(
            "switch.valve_reversal_enable.6",
            65006,
            1615,
            access=Access.READ_WRITE,
            decode_as="boolean",
            category="config",
            channel=6,
        ),
    )
