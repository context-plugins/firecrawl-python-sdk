from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Crawl404ErrorCancelCrawl(SdkBaseModel):
    error: Optional[str] = UNSET


class Crawl404ErrorCancelCrawlDict(TypedDict):
    error: NotRequired[str]
