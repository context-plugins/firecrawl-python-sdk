from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExtractStatusResponse(str, Enum):
    """The current status of the extract job"""

    COMPLETED = "completed"
    PROCESSING = "processing"
    FAILED = "failed"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusExtractStatusResponseOrStr: TypeAlias = Annotated[
    StatusExtractStatusResponse | str, open_enum_validator(StatusExtractStatusResponse)
]
