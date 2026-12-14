from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_map_response import LinksMapResponse, LinksMapResponseDict


class MapResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    links: Optional[list[LinksMapResponse]] = UNSET


class MapResponseDict(TypedDict):
    success: NotRequired[bool]
    links: NotRequired[list[LinksMapResponseDict]]
