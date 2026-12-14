from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImagesVariant(SdkBaseModel):
    url: str
    """Image URL."""

    alt: Optional[str] = UNSET
    """Alternative text for the image."""


class ImagesVariantDict(TypedDict):
    url: str
    alt: NotRequired[str]
