from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_scrape_response import DataScrapeResponse, DataScrapeResponseDict


class ScrapeResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataScrapeResponse] = UNSET


class ScrapeResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataScrapeResponseDict]
