from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SitemapData(str, Enum):
    """Sitemap handling strategy"""

    SKIP = "skip"
    INCLUDE = "include"

    __str__ = str.__str__


SitemapDataOrStr: TypeAlias = Annotated[SitemapData | str, open_enum_validator(SitemapData)]
