from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_crawl_params_preview_response import DataCrawlParamsPreviewResponse, DataCrawlParamsPreviewResponseDict


class CrawlParamsPreviewResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataCrawlParamsPreviewResponse] = UNSET


class CrawlParamsPreviewResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataCrawlParamsPreviewResponseDict]
