from .nodes.sync_workflow import SyncImageOutput
from .nodes.string_formater import AnythingToString

NODE_CLASS_MAPPINGS = {
    "Sync Image Output": SyncImageOutput,
    "Anything To String": AnythingToString,
}
__all__ = ["NODE_CLASS_MAPPINGS"]
