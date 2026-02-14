import os
import json
import folder_paths
from logging import info


class ExtractPromote:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("STRING", "STRING", "INT", "INT", "INT", "INT", "FLOAT")
    RETURN_NAMES = (
        "positive_prompt",
        "negative_prompt",
        "width",
        "height",
        "seed",
        "steps",
        "cfg",
    )
    FUNCTION = "execute"
    _work_dir = os.path.join(folder_paths.get_input_directory(), "prompt")

    @classmethod
    def INPUT_TYPES(cls):
        file_types = ["json", "jsonl"]
        candidate_files = {}
        for t in file_types:
            file_list = []
            for item in os.listdir(cls._work_dir):
                if item.endswith(f".{t}"):
                    file_list.append(str(item))
                if not file_list:
                    file_list = [f"[No .{t} file found in `{cls._work_dir}`]"]
                file_list.sort()
                candidate_files[t] = file_list
        return {
            "required": {
                "padding_file_path": (candidate_files["jsonl"],),
                "finish_file_path": (candidate_files["jsonl"],),
                "start_index": ("INT", {"default": 0}),
                "default_width": ("INT", {"default": 512}),
                "default_height": ("INT", {"default": 512}),
                "default_seed": ("INT", {"default": 0}),
                "default_steps": ("INT", {"default": 7}),
                "default_cfg": ("FLOAT", {"default": 1.0}),
            },
        }

    @classmethod
    def IS_CHANGED(
        cls,
        padding_file_path: str,
        finish_file_path: str,
        start_index: int,
        default_width: int,
        default_height: int,
        default_seed: int,
        default_steps: int,
        default_cfg: float,
    ):
        return float("NaN")

    def execute(
        self,
        padding_file_path: str,
        finish_file_path: str,
        start_index: int,
        default_width: int,
        default_height: int,
        default_seed: int,
        default_steps: int,
        default_cfg: float,
    ) -> tuple[str, str, int, int, int, int, float]:
        padding_file_path = os.path.join(self._work_dir, padding_file_path)
        finish_file_path = os.path.join(self._work_dir, finish_file_path)
        with open(padding_file_path, "r", encoding="utf-8") as f:
            content = f.readlines()
        content = list(filter(lambda item: item.strip() != "", content))
        selected_content = content.pop(start_index)
        with open(padding_file_path, "w", encoding="utf-8") as f:
            f.writelines(content)
        with open(finish_file_path, "a", encoding="utf-8") as f:
            f.write(selected_content)
        image_config = json.loads(selected_content)
        image_config["width"] = (
            default_width
            if image_config.get("width") is None
            else image_config.get("width", default_width)
        )
        image_config["height"] = (
            default_height
            if image_config.get("height") is None
            else image_config.get("height", default_width)
        )
        image_config["seed"] = (
            default_seed
            if image_config.get("seed") is None
            else image_config.get("seed", default_width)
        )
        image_config["steps"] = (
            default_steps
            if image_config.get("steps") is None
            else image_config.get("steps", default_width)
        )
        image_config["cfg"] = (
            default_cfg
            if image_config.get("cfg") is None
            else image_config.get("cfg", default_width)
        )
        info(image_config)

        return (
            image_config["positive_prompt"],
            image_config["negative_prompt"],
            image_config["width"],
            image_config["height"],
            image_config["seed"],
            image_config["steps"],
            image_config["cfg"],
        )


class SaveImageInfo:
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("json_string",)
    OUTPUT_NODE = True
    FUNCTION = "execute"
    CATEGORY = "Nekokit"
    _work_dir = folder_paths.get_output_directory()

    @classmethod
    def INPUT_TYPES(cls):
        file_types = ["jsonl"]
        candidate_files = {}
        for t in file_types:
            file_list = []
            for item in os.listdir(cls._work_dir):
                if item.endswith(f".{t}"):
                    file_list.append(str(item))
                if not file_list:
                    file_list = [f"[No .{t} file found in `{cls._work_dir}`]"]
                file_list.sort()
                candidate_files[t] = file_list
        return {
            "required": {
                "image_id": ("INT", {"default": 0}),
                "positive_prompt": ("STRING", {"default": ""}),
                "negative_prompt": ("STRING", {"default": ""}),
                "width": ("INT", {"default": 512}),
                "height": ("INT", {"default": 512}),
                "seed": ("INT", {"default": 0}),
                "steps": ("INT", {"default": 0}),
                "cfg": ("FLOAT", {"default": 0.0}),
                "prompt_logs_file": (candidate_files["jsonl"],),
            },
        }

    @classmethod
    def IS_CHANGED(
        cls,
        image_id: int,
        positive_prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int,
        steps: int,
        cfg: float,
        prompt_logs_file: str,
    ):
        return float("NaN")

    def execute(
        self,
        image_id: int,
        positive_prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int,
        steps: int,
        cfg: float,
        prompt_logs_file: str,
    ) -> tuple[str]:
        prompt_logs_file = os.path.join(self._work_dir, prompt_logs_file)
        image_info = {
            "image_id": image_id,
            "positive_prompt": positive_prompt,
            "negative_prompt": negative_prompt,
            "width": width,
            "height": height,
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
        }
        json_string = json.dumps(image_info, ensure_ascii=False)
        with open(prompt_logs_file, "a", encoding="utf-8") as f:
            f.write(json_string + "\n")
        return (json_string,)


class FilenamePrefix:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "fstring": ("STRING", {"default": "[{image_id:06}]{seed}"}),
                "image_info": ("STRING",),
            },
        }

    def execute(self, fstring: str, image_info: str) -> tuple[str]:
        return (fstring.format(**json.loads(image_info)),)


class ImageInfoToMarkdown:
    CATEGORY = "Nekokit"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image_info": ("STRING",),
            },
        }

    def execute(self, image_info: str) -> tuple[str]:
        image_info = json.loads(image_info)
        return (
            f"Image_ID: {image_info.get('image_id', '**缺失**')}\n"
            f"Positive_Prompt: {image_info.get('positive_prompt', '**缺失**')}\n"
            f"Negative_Prompt: {image_info.get('negative_prompt', '**缺失**')}\n"
            f"Width: {image_info.get('width', '**缺失**')}\n"
            f"Height: {image_info.get('height', '**缺失**')}\n"
            f"Seed: {image_info.get('seed', '**缺失**')}\n"
            f"Steps: {image_info.get('steps', '**缺失**')}\n"
            f"CFG: {image_info.get('cfg', '**缺失**')}\n",
        )
