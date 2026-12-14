from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrawlParamsPreview500ErrorCrawlParamsPreview(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class CrawlParamsPreview500ErrorCrawlParamsPreviewDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
