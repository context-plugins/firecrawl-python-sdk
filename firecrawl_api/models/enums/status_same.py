from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSame(str, Enum):
    SAME = "same"
    NEW = "new"
    CHANGED = "changed"
    REMOVED = "removed"
    ERROR = "error"

    __str__ = str.__str__


StatusSameOrStr: TypeAlias = Annotated[StatusSame | str, open_enum_validator(StatusSame)]
