from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCancelled(str, Enum):
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusCancelledOrStr: TypeAlias = Annotated[StatusCancelled | str, open_enum_validator(StatusCancelled)]
