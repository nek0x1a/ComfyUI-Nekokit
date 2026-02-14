from .utils import any_type


class AnythingToString:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "anything": (any_type,),
            },
            "optional": {},
        }

    def execute(self, anything: str) -> tuple[str]:
        return ("{}".format(anything),)


class StringToNumber:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("INT", "FLOAT")
    RETURN_NAMES = ("integer", "float")
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "number_string": ("STRING",),
            },
            "optional": {},
        }

    def execute(self, number_string: str) -> tuple[int, float]:
        return (int(number_string), float(number_string))
