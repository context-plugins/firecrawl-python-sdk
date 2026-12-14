from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.type_click import TypeClickOrStr


class Click(SdkBaseModel):
    type_: TypeClickOrStr = Field(alias="type")
    """Click on an element"""

    selector: str
    """Query selector to find the element by"""

    all: bool = False
    """Clicks all elements matched by the selector, not just the first one. Does not throw an error if no elements match
    the selector."""


class ClickDict(TypedDict):
    type_: TypeClickOrStr
    selector: str
    all: NotRequired[bool]
