from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchScrapeErrors429ErrorGetBatchScrapeErrors(SdkBaseModel):
    error: Optional[str] = UNSET


class BatchScrapeErrors429ErrorGetBatchScrapeErrorsDict(TypedDict):
    error: NotRequired[str]
