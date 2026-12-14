from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_images import TypeImagesOrStr


class Images(SdkBaseModel):
    type_: TypeImagesOrStr = Field(alias="type")


class ImagesDict(TypedDict):
    type_: TypeImagesOrStr
