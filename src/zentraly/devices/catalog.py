"""Zentraly device definitions."""

from enum import Enum
from typing import TypedDict


class DeviceModel(Enum):
    """Supported Zentraly device models."""

    ZTTIN = "zttin"
    ZTBIN = "ztbin"
    ZTTWZ = "zttwz"
    ZTREA = "ztrea"
    ZTEIM = "zteim"
    ZTIKD = "ztikd"
    ZTIKS = "ztiks"
    ZTHZB = "zthzb"
    ZTHG2 = "zthg2"
    ZTAAK = "ztaak"
    ZTTZB = "zttzb"
    ZTAAI = "ztaai"
    ZTMWZ = "ztmwz"
    ZTBZB = "ztbzb"
    ZTBZH = "ztbzh"
    ZTEIE = "zteie"
    ZTIIO = "ztiio"
    ZTMTZ = "ztmtz"
    ZTHKA = "zthka"
    ZTHKV = "zthkv"
    ZTTRV = "zttrv"
    ZTHKD = "zthkd"
    ZTLGS = "ztlgs"
    ZTAAM = "ztaam"
    ZTWKV = "ztwkv"
    ZTWKC = "ztwkc"
    ZTWKR = "ztwkr"
    ZTCCZ = "ztccz"
    ZTCCY = "ztccy"
    ZTPRD = "ztprd"
    OESAO = "oesao"
    OESAM = "oesam"
    UNKNOWN = "unknown"


class DeviceDefinition(TypedDict):
    """Definition of a supported Zentraly device."""

    model: DeviceModel
    commercial_name: str
    product_codes: tuple[str, ...]
    supports_zeroconf: bool
    supports_periodic_polling: bool
    allowed_child_models: frozenset[DeviceModel]
    max_children: int | None


DEVICE_PREFIXES: dict[str, DeviceDefinition] = {
    "ZTTIN": {
        "model": DeviceModel.ZTTIN,
        "commercial_name": "Termostato Inalámbrico Wi-Fi",
        "product_codes": ("10001880",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(
            {
                DeviceModel.ZTBIN,
            }
        ),
        "max_children": 1,
    },
    "ZTBIN": {
        "model": DeviceModel.ZTBIN,
        "commercial_name": "Extensión de Caldera Inalámbrica Wi-Fi",
        "product_codes": ("10001880",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTTWZ": {
        "model": DeviceModel.ZTTWZ,
        "commercial_name": "Termostato Wi-Fi Zentraly Home",
        "product_codes": ("10002026",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTREA": {
        "model": DeviceModel.ZTREA,
        "commercial_name": "Radiador Eléctrico Broen E Smart",
        "product_codes": ("10001827", "10001828", "10001830"),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTEIM": {
        "model": DeviceModel.ZTEIM,
        "commercial_name": "Enchufe Mini Wi-Fi",
        "product_codes": ("10002025",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTIKD": {
        "model": DeviceModel.ZTIKD,
        "commercial_name": "Smart Switch Kinetic Dual Wi-Fi",
        "product_codes": ("10001893",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTIKS": {
        "model": DeviceModel.ZTIKS,
        "commercial_name": "Smart Switch Kinetic Simple Wi-Fi",
        "product_codes": ("10001901",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTHZB": {
        "model": DeviceModel.ZTHZB,
        "commercial_name": "Puerta de Enlace Zentraly Home",
        "product_codes": ("10001871",),
        "supports_zeroconf": True,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(
            {
                DeviceModel.ZTTWZ,
                DeviceModel.ZTTZB,
                DeviceModel.ZTBZB,
                DeviceModel.ZTAAI,
                DeviceModel.ZTBZH,
                DeviceModel.ZTEIE,
                DeviceModel.ZTMWZ,
                DeviceModel.ZTIIO,
                DeviceModel.ZTMTZ,
                DeviceModel.ZTHKA,
                DeviceModel.ZTHKV,
                DeviceModel.ZTTRV,
                DeviceModel.ZTHKD,
                DeviceModel.ZTLGS,
                DeviceModel.ZTAAM,
                DeviceModel.OESAO,
                DeviceModel.OESAM,
            }
        ),
        "max_children": None,
    },
    "ZTHG2": {
        "model": DeviceModel.ZTHG2,
        "commercial_name": "Puerta de Enlace ZH Plus",
        "product_codes": ("10002648",),
        "supports_zeroconf": True,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(
            {
                DeviceModel.ZTTWZ,
                DeviceModel.ZTTZB,
                DeviceModel.ZTBZB,
                DeviceModel.ZTAAI,
                DeviceModel.ZTBZH,
                DeviceModel.ZTEIE,
                DeviceModel.ZTMWZ,
                DeviceModel.ZTIIO,
                DeviceModel.ZTMTZ,
                DeviceModel.ZTHKA,
                DeviceModel.ZTHKV,
                DeviceModel.ZTTRV,
                DeviceModel.ZTHKD,
                DeviceModel.ZTLGS,
                DeviceModel.ZTAAM,
                DeviceModel.OESAO,
                DeviceModel.OESAM,
            }
        ),
        "max_children": None,
    },
    "ZTAAK": {
        "model": DeviceModel.ZTAAK,
        "commercial_name": "Puerta de Enlace ZH Lite",
        "product_codes": ("10002699",),
        "supports_zeroconf": True,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(
            {
                DeviceModel.ZTTWZ,
                DeviceModel.ZTTZB,
                DeviceModel.ZTBZB,
                DeviceModel.ZTAAI,
                DeviceModel.ZTBZH,
                DeviceModel.ZTEIE,
                DeviceModel.ZTMWZ,
                DeviceModel.ZTIIO,
                DeviceModel.ZTMTZ,
                DeviceModel.ZTHKA,
                DeviceModel.ZTHKV,
                DeviceModel.ZTTRV,
                DeviceModel.ZTHKD,
                DeviceModel.ZTLGS,
                DeviceModel.ZTAAM,
                DeviceModel.OESAO,
                DeviceModel.OESAM,
            }
        ),
        "max_children": None,
    },
    "ZTTZB": {
        "model": DeviceModel.ZTTZB,
        "commercial_name": "Termostato Zentraly Home",
        "product_codes": ("10001872",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTBZB": {
        "model": DeviceModel.ZTBZB,
        "commercial_name": "Módulo de Caldera Zentraly Home",
        "product_codes": ("10001873",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTBZH": {
        "model": DeviceModel.ZTBZH,
        "commercial_name": "Módulo de Caldera ZH Mini",
        "product_codes": ("10002710",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTAAI": {
        "model": DeviceModel.ZTAAI,
        "commercial_name": "Termostato ZH Mini",
        "product_codes": ("10002705",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTEIE": {
        "model": DeviceModel.ZTEIE,
        "commercial_name": "Enchufe Kinetic Wi-Fi ZH",
        "product_codes": ("10002006",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTMWZ": {
        "model": DeviceModel.ZTMWZ,
        "commercial_name": "Termostato Wi-Fi Mini",
        "product_codes": ("10001988", "10001986"),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTIIO": {
        "model": DeviceModel.ZTIIO,
        "commercial_name": "Monitor de Caldera",
        "product_codes": ("10002711",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTMTZ": {
        "model": DeviceModel.ZTMTZ,
        "commercial_name": "Multizona Zentraly Home",
        "product_codes": ("10001874",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTHKA": {
        "model": DeviceModel.ZTHKA,
        "commercial_name": "Controlador de Zona Zentraly Home",
        "product_codes": ("10001892",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTHKV": {
        "model": DeviceModel.ZTHKV,
        "commercial_name": "Control de Zona Dual Zentraly Home",
        "product_codes": ("10002701",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTTRV": {
        "model": DeviceModel.ZTTRV,
        "commercial_name": "TRV Zentraly Home",
        "product_codes": ("10001981",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTHKD": {
        "model": DeviceModel.ZTHKD,
        "commercial_name": "Smart Switch Dual Kinetic Zentraly Home",
        "product_codes": ("10002005",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTLGS": {
        "model": DeviceModel.ZTLGS,
        "commercial_name": "Electroválvula Zentraly Home",
        "product_codes": ("10002668",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTAAM": {
        "model": DeviceModel.ZTAAM,
        "commercial_name": "Smart Plug Repetidor Zentraly Home",
        "product_codes": ("10002872",),
        "supports_zeroconf": False,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTWKV": {
        "model": DeviceModel.ZTWKV,
        "commercial_name": "Smart Switch Dimmer Kinetic Wi-Fi",
        "product_codes": ("10001921",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTWKC": {
        "model": DeviceModel.ZTWKC,
        "commercial_name": "Smart Switch Contacto Seco Kinetic Wi-Fi",
        "product_codes": ("10001960",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTWKR": {
        "model": DeviceModel.ZTWKR,
        "commercial_name": "Smart Switch Roller Kinetic Wi-Fi",
        "product_codes": ("10002762",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTCCZ": {
        "model": DeviceModel.ZTCCZ,
        "commercial_name": "Controlador CCZ 4.4",
        "product_codes": ("10001885",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTCCY": {
        "model": DeviceModel.ZTCCY,
        "commercial_name": "Controlador CCZ 8.8",
        "product_codes": ("10001886",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "ZTPRD": {
        "model": DeviceModel.ZTPRD,
        "commercial_name": "Unidad de Control Bomba Kinetic Wi-Fi",
        "product_codes": ("10002031",),
        "supports_zeroconf": True,
        "supports_periodic_polling": True,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "OESAO": {
        "model": DeviceModel.OESAO,
        "commercial_name": "Sensor de Agua Zentraly Home",
        "product_codes": ("10002647",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
    "OESAM": {
        "model": DeviceModel.OESAM,
        "commercial_name": "Sensor de Apertura Zentraly Home",
        "product_codes": ("10002700",),
        "supports_zeroconf": False,
        "supports_periodic_polling": False,
        "allowed_child_models": frozenset(),
        "max_children": 0,
    },
}


def get_device_definition(
    device_id: str,
) -> DeviceDefinition | None:
    """Return the Zentraly device definition for a device ID."""

    prefix = device_id[:5]

    return DEVICE_PREFIXES.get(prefix)


def get_device_model(
    device_id: str,
) -> DeviceModel:
    """Return the Zentraly device model for a device ID."""

    device_info = get_device_definition(device_id)

    if device_info is None:
        return DeviceModel.UNKNOWN

    return device_info["model"]


def supports_zeroconf_setup(
    device_id: str,
) -> bool:
    """Return whether a device supports direct Zeroconf setup."""

    device_info = get_device_definition(device_id)

    if device_info is None:
        return False

    return device_info["supports_zeroconf"]


def supports_child_devices(
    device_id: str,
) -> bool:
    """Return whether a Zentraly device supports child devices."""

    device_info = get_device_definition(device_id)

    if device_info is None:
        return False

    return bool(device_info["allowed_child_models"])


def is_allowed_child_device(
    parent_device_id: str,
    child_device_id: str,
) -> bool:
    """Return whether a device model is allowed as a child."""

    parent_info = get_device_definition(parent_device_id)

    if parent_info is None:
        return False

    child_model = get_device_model(child_device_id)

    if child_model is DeviceModel.UNKNOWN:
        return False

    return child_model in parent_info["allowed_child_models"]


def get_max_child_devices(
    device_id: str,
) -> int | None:
    """Return the child limit, or None when the parent has no limit."""

    device_info = get_device_definition(device_id)

    if device_info is None:
        return 0

    return device_info["max_children"]
