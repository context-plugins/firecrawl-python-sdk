from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scrape500ErrorScrapeAndExtractFromUrl(SdkBaseModel):
    success: Optional[bool] = UNSET
    code: Optional[str] = UNSET
    error: Optional[str] = UNSET


class Scrape500ErrorScrapeAndExtractFromUrlDict(TypedDict):
    success: NotRequired[bool]
    code: NotRequired[str]
    error: NotRequired[str]
