from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrawlActive402ErrorGetActiveCrawls(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class CrawlActive402ErrorGetActiveCrawlsDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
