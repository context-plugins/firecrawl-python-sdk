from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_screenshot import TypeScreenshotOrStr
from .viewport import Viewport, ViewportDict


class Screenshot(SdkBaseModel):
    type_: TypeScreenshotOrStr = Field(alias="type")
    full_page: bool = Field(default=False, alias="fullPage")
    """Whether to capture a full-page screenshot (ignores viewport.height) or limit to the current viewport."""

    quality: Optional[int] = UNSET
    """The quality of the screenshot, from 1 to 100. 100 is the highest quality."""

    viewport: Optional[Viewport] = UNSET


class ScreenshotDict(TypedDict):
    type_: TypeScreenshotOrStr
    full_page: NotRequired[bool]
    quality: NotRequired[int]
    viewport: NotRequired[ViewportDict]
