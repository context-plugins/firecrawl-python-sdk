from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction import Direction, DirectionOrStr
from .enums.type_scroll import TypeScrollOrStr


class Scroll(SdkBaseModel):
    type_: TypeScrollOrStr = Field(alias="type")
    """Scroll the page or a specific element"""

    direction: DirectionOrStr = Direction.DOWN
    """Direction to scroll"""

    selector: Optional[str] = UNSET
    """Query selector for the element to scroll"""


class ScrollDict(TypedDict):
    type_: TypeScrollOrStr
    direction: NotRequired[DirectionOrStr]
    selector: NotRequired[str]
