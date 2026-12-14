from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Map402ErrorMapUrls(SdkBaseModel):
    error: Optional[str] = UNSET


class Map402ErrorMapUrlsDict(TypedDict):
    error: NotRequired[str]
