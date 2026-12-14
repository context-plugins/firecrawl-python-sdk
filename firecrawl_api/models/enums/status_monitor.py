from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMonitor(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    DELETED = "deleted"

    __str__ = str.__str__


StatusMonitorOrStr: TypeAlias = Annotated[StatusMonitor | str, open_enum_validator(StatusMonitor)]
