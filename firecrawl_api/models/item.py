from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .availability_item import AvailabilityItem, AvailabilityItemDict
from .identifiers import Identifiers, IdentifiersDict
from .images_item import ImagesItem, ImagesItemDict
from .price_item import PriceItem, PriceItemDict


class Item(SdkBaseModel):
    id: Optional[str] = UNSET
    """The item identifier."""

    name: str
    """The item name."""

    description: OptionalNullable[str] = UNSET
    """The item description."""

    images: Optional[list[ImagesItem]] = UNSET
    """Item images."""

    price: Optional[PriceItem] = UNSET
    """The price of the item."""

    availability: Optional[AvailabilityItem] = UNSET
    """The availability of the item."""

    dietary: Optional[list[str]] = UNSET
    """Dietary tags for the item (e.g. ['vegetarian'])."""

    calories: OptionalNullable[float] = UNSET
    """The item's calorie count."""

    option_groups: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="optionGroups")
    """Option/modifier groups for the item."""

    identifiers: Optional[Identifiers] = UNSET
    """Merchant-specific identifiers for the item."""

    url: OptionalNullable[str] = UNSET
    """The canonical URL of the item."""

    source_url: OptionalNullable[str] = Field(default=UNSET, alias="sourceUrl")
    """The URL the item was extracted from."""


class ItemDict(TypedDict):
    id: NotRequired[str]
    name: str
    description: NotRequired[str | None]
    images: NotRequired[list[ImagesItemDict]]
    price: NotRequired[PriceItemDict]
    availability: NotRequired[AvailabilityItemDict]
    dietary: NotRequired[list[str]]
    calories: NotRequired[float | None]
    option_groups: NotRequired[list[dict[str, Any]]]
    identifiers: NotRequired[IdentifiersDict]
    url: NotRequired[str | None]
    source_url: NotRequired[str | None]
