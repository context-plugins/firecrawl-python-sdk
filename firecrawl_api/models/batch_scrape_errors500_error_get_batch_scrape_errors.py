from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchScrapeErrors500ErrorGetBatchScrapeErrors(SdkBaseModel):
    error: Optional[str] = UNSET


class BatchScrapeErrors500ErrorGetBatchScrapeErrorsDict(TypedDict):
    error: NotRequired[str]
