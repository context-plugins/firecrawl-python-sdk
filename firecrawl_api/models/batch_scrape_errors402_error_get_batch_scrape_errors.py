from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchScrapeErrors402ErrorGetBatchScrapeErrors(SdkBaseModel):
    error: Optional[str] = UNSET


class BatchScrapeErrors402ErrorGetBatchScrapeErrorsDict(TypedDict):
    error: NotRequired[str]
