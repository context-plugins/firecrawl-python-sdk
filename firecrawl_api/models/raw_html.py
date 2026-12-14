from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_raw_html import TypeRawHtmlOrStr


class RawHtml(SdkBaseModel):
    type_: TypeRawHtmlOrStr = Field(alias="type")


class RawHtmlDict(TypedDict):
    type_: TypeRawHtmlOrStr
