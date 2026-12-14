from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Map500ErrorMapUrls(SdkBaseModel):
    error: Optional[str] = UNSET


class Map500ErrorMapUrlsDict(TypedDict):
    error: NotRequired[str]
