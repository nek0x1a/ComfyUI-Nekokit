from .nodes.sync_workflow import SyncImageOutput
from .nodes.format_convert import AnythingToString
from .nodes.format_convert import StringToNumber
from .nodes.image_info import ExtractPromote
from .nodes.image_info import SaveImageInfo
from .nodes.image_info import FilenamePrefix

NODE_CLASS_MAPPINGS = {
    "Sync Image Output": SyncImageOutput,
    "Anything To String": AnythingToString,
    "String To Number": StringToNumber,
    "Extract Promote": ExtractPromote,
    "Save Image Info": SaveImageInfo,
    "Filename Prefix": FilenamePrefix,
}
__all__ = ["NODE_CLASS_MAPPINGS"]
