from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeScroll(str, Enum):
    """Scroll the page or a specific element"""

    SCROLL = "scroll"

    __str__ = str.__str__


TypeScrollOrStr: TypeAlias = Annotated[TypeScroll | str, open_enum_validator(TypeScroll)]
