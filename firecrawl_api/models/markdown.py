from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_markdown import TypeMarkdownOrStr


class Markdown(SdkBaseModel):
    type_: TypeMarkdownOrStr = Field(alias="type")


class MarkdownDict(TypedDict):
    type_: TypeMarkdownOrStr
