from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_links import TypeLinksOrStr


class Links(SdkBaseModel):
    type_: TypeLinksOrStr = Field(alias="type")


class LinksDict(TypedDict):
    type_: TypeLinksOrStr
