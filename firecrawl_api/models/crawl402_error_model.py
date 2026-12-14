from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Crawl402ErrorModel(SdkBaseModel):
    error: Optional[str] = UNSET


class Crawl402ErrorModelDict(TypedDict):
    error: NotRequired[str]
