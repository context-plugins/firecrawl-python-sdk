from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrawlErrors402ErrorGetCrawlErrors(SdkBaseModel):
    error: Optional[str] = UNSET


class CrawlErrors402ErrorGetCrawlErrorsDict(TypedDict):
    error: NotRequired[str]
