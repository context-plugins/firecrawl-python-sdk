from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeScrape(str, Enum):
    """Scrape the current page content, returns the url and the html."""

    SCRAPE = "scrape"

    __str__ = str.__str__


TypeScrapeOrStr: TypeAlias = Annotated[TypeScrape | str, open_enum_validator(TypeScrape)]
