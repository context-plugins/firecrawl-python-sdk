from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVideo(str, Enum):
    VIDEO = "video"

    __str__ = str.__str__


TypeVideoOrStr: TypeAlias = Annotated[TypeVideo | str, open_enum_validator(TypeVideo)]
