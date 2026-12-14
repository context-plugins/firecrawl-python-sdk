from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_branding import TypeBrandingOrStr


class Branding(SdkBaseModel):
    type_: TypeBrandingOrStr = Field(alias="type")


class BrandingDict(TypedDict):
    type_: TypeBrandingOrStr
