from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_product import TypeProductOrStr


class Product(SdkBaseModel):
    type_: TypeProductOrStr = Field(alias="type")


class ProductDict(TypedDict):
    type_: TypeProductOrStr
