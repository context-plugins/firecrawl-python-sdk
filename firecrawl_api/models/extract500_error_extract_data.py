from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Extract500ErrorExtractData(SdkBaseModel):
    error: Optional[str] = UNSET


class Extract500ErrorExtractDataDict(TypedDict):
    error: NotRequired[str]
