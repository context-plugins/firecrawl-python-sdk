from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_cancelled import StatusCancelledOrStr


class CrawlResponseCancelCrawl(SdkBaseModel):
    status: Optional[StatusCancelledOrStr] = UNSET


class CrawlResponseCancelCrawlDict(TypedDict):
    status: NotRequired[StatusCancelledOrStr]
