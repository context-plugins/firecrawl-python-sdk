from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scrape429ErrorGetScrapeStatusModel(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class Scrape429ErrorGetScrapeStatusModelDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
