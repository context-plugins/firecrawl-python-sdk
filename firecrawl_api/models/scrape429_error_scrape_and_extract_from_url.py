from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scrape429ErrorScrapeAndExtractFromUrl(SdkBaseModel):
    error: Optional[str] = UNSET


class Scrape429ErrorScrapeAndExtractFromUrlDict(TypedDict):
    error: NotRequired[str]
