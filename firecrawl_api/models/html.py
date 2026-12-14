from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_html import TypeHtmlOrStr


class Html(SdkBaseModel):
    type_: TypeHtmlOrStr = Field(alias="type")


class HtmlDict(TypedDict):
    type_: TypeHtmlOrStr
