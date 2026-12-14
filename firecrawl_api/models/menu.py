from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_menu import TypeMenuOrStr


class Menu(SdkBaseModel):
    type_: TypeMenuOrStr = Field(alias="type")


class MenuDict(TypedDict):
    type_: TypeMenuOrStr
