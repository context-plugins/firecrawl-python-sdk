from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeClick(str, Enum):
    """Click on an element"""

    CLICK = "click"

    __str__ = str.__str__


TypeClickOrStr: TypeAlias = Annotated[TypeClick | str, open_enum_validator(TypeClick)]
