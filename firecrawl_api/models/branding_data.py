from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .colors import Colors, ColorsDict
from .components import Components, ComponentsDict
from .enums.color_scheme import ColorSchemeOrStr
from .font import Font, FontDict
from .images_branding import ImagesBranding, ImagesBrandingDict
from .spacing import Spacing, SpacingDict
from .typography import Typography, TypographyDict


class BrandingData(SdkBaseModel):
    """Branding information extracted from the page if ``branding`` is in ``formats``. Includes colors, fonts,
    typography, spacing, components, and more."""

    color_scheme: Optional[ColorSchemeOrStr] = Field(default=UNSET, alias="colorScheme")
    """The detected color scheme of the page."""

    logo: OptionalNullable[str] = UNSET
    """URL of the primary logo."""

    colors: OptionalNullable[Colors] = UNSET
    """Brand colors extracted from the page."""

    fonts: OptionalNullable[list[Font]] = UNSET
    """Array of font families used on the page."""

    typography: OptionalNullable[Typography] = UNSET
    """Detailed typography information."""

    spacing: OptionalNullable[Spacing] = UNSET
    """Spacing and layout information."""

    components: OptionalNullable[Components] = UNSET
    """UI component styles."""

    icons: OptionalNullable[dict[str, Any]] = UNSET
    """Icon style information."""

    images: OptionalNullable[ImagesBranding] = UNSET
    """Brand images."""

    animations: OptionalNullable[dict[str, Any]] = UNSET
    """Animation and transition settings."""

    layout: OptionalNullable[dict[str, Any]] = UNSET
    """Layout configuration (grid, header/footer heights)."""

    personality: OptionalNullable[dict[str, Any]] = UNSET
    """Brand personality traits (tone, energy, target audience)."""


class BrandingDataDict(TypedDict):
    color_scheme: NotRequired[ColorSchemeOrStr]
    logo: NotRequired[str | None]
    colors: NotRequired[ColorsDict | None]
    fonts: NotRequired[list[FontDict] | None]
    typography: NotRequired[TypographyDict | None]
    spacing: NotRequired[SpacingDict | None]
    components: NotRequired[ComponentsDict | None]
    icons: NotRequired[dict[str, Any] | None]
    images: NotRequired[ImagesBrandingDict | None]
    animations: NotRequired[dict[str, Any] | None]
    layout: NotRequired[dict[str, Any] | None]
    personality: NotRequired[dict[str, Any] | None]
