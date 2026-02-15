from pathlib import Path
import os


class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False


any_type = AnyType("*")


def get_specified_type(directory: Path, type_suffix: str):
    file_list = []
    for item in os.listdir(directory):
        if item.endswith(f".{type_suffix}"):
            file_list.append(str(item))
        file_list.sort()
    return file_list
