from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCrawlTarget(str, Enum):
    CRAWL = "crawl"

    __str__ = str.__str__


TypeCrawlTargetOrStr: TypeAlias = Annotated[TypeCrawlTarget | str, open_enum_validator(TypeCrawlTarget)]
