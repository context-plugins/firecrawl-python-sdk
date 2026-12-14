from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scrape500ErrorGetScrapeStatus(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class Scrape500ErrorGetScrapeStatusDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
