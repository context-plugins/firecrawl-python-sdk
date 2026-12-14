from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_wait_by_duration import TypeWaitByDurationOrStr


class WaitByDuration(SdkBaseModel):
    type_: TypeWaitByDurationOrStr = Field(alias="type")
    """Wait for a specified amount of milliseconds"""

    milliseconds: int
    """Number of milliseconds to wait"""


class WaitByDurationDict(TypedDict):
    type_: TypeWaitByDurationOrStr
    milliseconds: int
