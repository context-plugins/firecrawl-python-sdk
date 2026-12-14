from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNews(str, Enum):
    NEWS = "news"

    __str__ = str.__str__


TypeNewsOrStr: TypeAlias = Annotated[TypeNews | str, open_enum_validator(TypeNews)]
