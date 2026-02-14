from .utils import any_type


class AnythingToString:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "anything": (any_type,),
            },
            "optional": {},
        }

    def execute(self, anything):
        return ("{}".format(anything),)
