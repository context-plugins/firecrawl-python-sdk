from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMenu(str, Enum):
    MENU = "menu"

    __str__ = str.__str__


TypeMenuOrStr: TypeAlias = Annotated[TypeMenu | str, open_enum_validator(TypeMenu)]
