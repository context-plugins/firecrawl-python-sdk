from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePressAKey(str, Enum):
    """Press a key on the page"""

    PRESS = "press"

    __str__ = str.__str__


TypePressAKeyOrStr: TypeAlias = Annotated[TypePressAKey | str, open_enum_validator(TypePressAKey)]
