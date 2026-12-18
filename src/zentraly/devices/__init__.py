"""Zentraly device implementations."""

from ..commands.base import ZentralyDeviceCommands
from .catalog import DeviceModel
from .oesam import OesamCommands
from .oesao import OesaoCommands
from .ztaai import ZtaaiCommands
from .ztaak import ZtaakCommands
from .ztaam import ZtaamCommands
from .ztbin import ZtbinCommands
from .ztbzb import ZtbzbCommands
from .ztbzh import ZtbzhCommands
from .ztccy import ZtccyCommands
from .ztccz import ZtcczCommands
from .zteie import ZteieCommands
from .zteim import ZteimCommands
from .zthg2 import Zthg2Commands
from .zthka import ZthkaCommands
from .zthkd import ZthkdCommands
from .zthkv import ZthkvCommands
from .zthzb import ZthzbCommands
from .ztiio import ZtiioCommands
from .ztikd import ZtikdCommands
from .ztiks import ZtiksCommands
from .ztlgs import ZtlgsCommands
from .ztmtz import ZtmtzCommands
from .ztmwz import ZtmwzCommands
from .ztprd import ZtprdCommands
from .ztrea import ZtreaCommands
from .zttin import ZttinCommands
from .zttrv import ZttrvCommands
from .zttwz import ZttwzCommands
from .zttzb import ZttzbCommands
from .ztwkc import ZtwkcCommands
from .ztwkr import ZtwkrCommands
from .ztwkv import ZtwkvCommands

DEVICE_COMMANDS: dict[
    DeviceModel,
    type[ZentralyDeviceCommands],
] = {
    DeviceModel.ZTTIN: ZttinCommands,
    DeviceModel.ZTBIN: ZtbinCommands,
    DeviceModel.ZTTWZ: ZttwzCommands,
    DeviceModel.ZTREA: ZtreaCommands,
    DeviceModel.ZTEIM: ZteimCommands,
    DeviceModel.ZTIKS: ZtiksCommands,
    DeviceModel.ZTIKD: ZtikdCommands,
    DeviceModel.ZTHZB: ZthzbCommands,
    DeviceModel.ZTHG2: Zthg2Commands,
    DeviceModel.ZTAAK: ZtaakCommands,
    DeviceModel.ZTTZB: ZttzbCommands,
    DeviceModel.ZTAAI: ZtaaiCommands,
    DeviceModel.ZTMWZ: ZtmwzCommands,
    DeviceModel.ZTBZB: ZtbzbCommands,
    DeviceModel.ZTBZH: ZtbzhCommands,
    DeviceModel.ZTEIE: ZteieCommands,
    DeviceModel.ZTIIO: ZtiioCommands,
    DeviceModel.ZTMTZ: ZtmtzCommands,
    DeviceModel.ZTHKA: ZthkaCommands,
    DeviceModel.ZTHKV: ZthkvCommands,
    DeviceModel.ZTTRV: ZttrvCommands,
    DeviceModel.ZTHKD: ZthkdCommands,
    DeviceModel.ZTLGS: ZtlgsCommands,
    DeviceModel.ZTAAM: ZtaamCommands,
    DeviceModel.ZTWKV: ZtwkvCommands,
    DeviceModel.ZTWKC: ZtwkcCommands,
    DeviceModel.ZTWKR: ZtwkrCommands,
    DeviceModel.ZTCCZ: ZtcczCommands,
    DeviceModel.ZTCCY: ZtccyCommands,
    DeviceModel.ZTPRD: ZtprdCommands,
    DeviceModel.OESAO: OesaoCommands,
    DeviceModel.OESAM: OesamCommands,
}


def get_device_commands(
    device_model: DeviceModel,
) -> ZentralyDeviceCommands:
    """Return the commands implementation for a device model."""

    command_class = DEVICE_COMMANDS.get(device_model)

    if command_class is None:
        raise ValueError(f"Unsupported Zentraly device model: {device_model}")

    return command_class()
