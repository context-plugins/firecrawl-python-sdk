from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchScrape402ErrorModel(SdkBaseModel):
    error: Optional[str] = UNSET


class BatchScrape402ErrorModelDict(TypedDict):
    error: NotRequired[str]
