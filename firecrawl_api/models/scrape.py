from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_scrape import TypeScrapeOrStr


class Scrape(SdkBaseModel):
    type_: TypeScrapeOrStr = Field(alias="type")
    """Scrape the current page content, returns the url and the html."""


class ScrapeDict(TypedDict):
    type_: TypeScrapeOrStr
