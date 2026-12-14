from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMeaningfulChange(str, Enum):
    ADDED = "added"
    REMOVED = "removed"
    CHANGED = "changed"

    __str__ = str.__str__


TypeMeaningfulChangeOrStr: TypeAlias = Annotated[TypeMeaningfulChange | str, open_enum_validator(TypeMeaningfulChange)]
