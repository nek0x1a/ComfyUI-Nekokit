class SyncImageOutput:
    CATEGORY = "Nekokit"
    RETURN_TYPES = (
        "IMAGE",
        "IMAGE",
    )
    RETURN_NAMES = ("image_a", "image_b")
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image_a": ("IMAGE",),
                "image_b": ("IMAGE",),
            }
        }

    def execute(self, image_a, image_b):
        return (image_a, image_b)
