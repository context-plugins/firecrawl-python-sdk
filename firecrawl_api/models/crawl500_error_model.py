from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Crawl500ErrorModel(SdkBaseModel):
    error: Optional[str] = UNSET


class Crawl500ErrorModelDict(TypedDict):
    error: NotRequired[str]
