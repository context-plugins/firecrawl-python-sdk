from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSearchTarget(str, Enum):
    SEARCH = "search"

    __str__ = str.__str__


TypeSearchTargetOrStr: TypeAlias = Annotated[TypeSearchTarget | str, open_enum_validator(TypeSearchTarget)]
