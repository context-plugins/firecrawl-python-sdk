from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_news import TypeNewsOrStr


class News(SdkBaseModel):
    type_: TypeNewsOrStr = Field(alias="type")


class NewsDict(TypedDict):
    type_: TypeNewsOrStr
