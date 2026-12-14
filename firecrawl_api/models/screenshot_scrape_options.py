from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_screenshot_scrape_options import TypeScreenshotScrapeOptionsOrStr
from .viewport import Viewport, ViewportDict


class ScreenshotScrapeOptions(SdkBaseModel):
    type_: TypeScreenshotScrapeOptionsOrStr = Field(alias="type")
    """Take a screenshot. The links will be in the response's ``actions.screenshots`` array."""

    full_page: bool = Field(default=False, alias="fullPage")
    """Whether to capture a full-page screenshot (ignores viewport.height) or limit to the current viewport."""

    quality: Optional[int] = UNSET
    """The quality of the screenshot, from 1 to 100. 100 is the highest quality."""

    viewport: Optional[Viewport] = UNSET


class ScreenshotScrapeOptionsDict(TypedDict):
    type_: TypeScreenshotScrapeOptionsOrStr
    full_page: NotRequired[bool]
    quality: NotRequired[int]
    viewport: NotRequired[ViewportDict]
