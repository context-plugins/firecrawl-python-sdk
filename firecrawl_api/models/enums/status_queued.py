from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusQueued(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PARTIAL = "partial"
    SKIPPED_OVERLAP = "skipped_overlap"

    __str__ = str.__str__


StatusQueuedOrStr: TypeAlias = Annotated[StatusQueued | str, open_enum_validator(StatusQueued)]
