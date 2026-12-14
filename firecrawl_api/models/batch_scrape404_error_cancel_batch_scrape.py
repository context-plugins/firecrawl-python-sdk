from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchScrape404ErrorCancelBatchScrape(SdkBaseModel):
    error: Optional[str] = UNSET


class BatchScrape404ErrorCancelBatchScrapeDict(TypedDict):
    error: NotRequired[str]
