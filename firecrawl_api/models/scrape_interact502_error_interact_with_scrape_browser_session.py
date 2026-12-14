from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScrapeInteract502ErrorInteractWithScrapeBrowserSession(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class ScrapeInteract502ErrorInteractWithScrapeBrowserSessionDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
