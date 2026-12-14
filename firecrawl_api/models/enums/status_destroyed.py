from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDestroyed(str, Enum):
    ACTIVE = "active"
    DESTROYED = "destroyed"

    __str__ = str.__str__


StatusDestroyedOrStr: TypeAlias = Annotated[StatusDestroyed | str, open_enum_validator(StatusDestroyed)]
