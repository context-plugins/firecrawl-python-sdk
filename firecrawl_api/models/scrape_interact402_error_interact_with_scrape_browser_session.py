from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScrapeInteract402ErrorInteractWithScrapeBrowserSession(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class ScrapeInteract402ErrorInteractWithScrapeBrowserSessionDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
