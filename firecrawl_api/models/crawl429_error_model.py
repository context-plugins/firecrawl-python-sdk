from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Crawl429ErrorModel(SdkBaseModel):
    error: Optional[str] = UNSET


class Crawl429ErrorModelDict(TypedDict):
    error: NotRequired[str]
