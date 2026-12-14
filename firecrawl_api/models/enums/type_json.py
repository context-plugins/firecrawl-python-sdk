from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeJson(str, Enum):
    JSON = "json"

    __str__ = str.__str__


TypeJsonOrStr: TypeAlias = Annotated[TypeJson | str, open_enum_validator(TypeJson)]
