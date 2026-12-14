from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventWebhook(str, Enum):
    COMPLETED = "completed"
    PAGE = "page"
    FAILED = "failed"
    STARTED = "started"

    __str__ = str.__str__


EventWebhookOrStr: TypeAlias = Annotated[EventWebhook | str, open_enum_validator(EventWebhook)]
