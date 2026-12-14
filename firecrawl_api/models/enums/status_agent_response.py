from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAgentResponse(str, Enum):
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    __str__ = str.__str__


StatusAgentResponseOrStr: TypeAlias = Annotated[StatusAgentResponse | str, open_enum_validator(StatusAgentResponse)]
