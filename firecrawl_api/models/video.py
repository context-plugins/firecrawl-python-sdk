from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_video import TypeVideoOrStr


class Video(SdkBaseModel):
    """Extract best-quality video from supported video URLs, e.g. YouTube. Returns a signed GCS URL."""

    type_: TypeVideoOrStr = Field(alias="type")


class VideoDict(TypedDict):
    type_: TypeVideoOrStr
