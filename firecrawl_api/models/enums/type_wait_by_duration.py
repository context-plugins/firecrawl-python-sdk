from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWaitByDuration(str, Enum):
    """Wait for a specified amount of milliseconds"""

    WAIT = "wait"

    __str__ = str.__str__


TypeWaitByDurationOrStr: TypeAlias = Annotated[TypeWaitByDuration | str, open_enum_validator(TypeWaitByDuration)]
