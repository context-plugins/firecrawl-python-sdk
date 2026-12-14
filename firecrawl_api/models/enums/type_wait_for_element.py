from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWaitForElement(str, Enum):
    """Wait for a specific element to appear"""

    WAIT = "wait"

    __str__ = str.__str__


TypeWaitForElementOrStr: TypeAlias = Annotated[TypeWaitForElement | str, open_enum_validator(TypeWaitForElement)]
