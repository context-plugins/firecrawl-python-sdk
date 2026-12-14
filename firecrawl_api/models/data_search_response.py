from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .images_data import ImagesData, ImagesDataDict
from .news_data import NewsData, NewsDataDict
from .web_data import WebData, WebDataDict


class DataSearchResponse(SdkBaseModel):
    """The search results. The arrays available will depend on the sources you specified in the request. By default, the
    ``web`` array will be returned."""

    web: Optional[list[WebData]] = UNSET
    images: Optional[list[ImagesData]] = UNSET
    news: Optional[list[NewsData]] = UNSET


class DataSearchResponseDict(TypedDict):
    web: NotRequired[list[WebDataDict]]
    images: NotRequired[list[ImagesDataDict]]
    news: NotRequired[list[NewsDataDict]]
