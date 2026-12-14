from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeHighlights(str, Enum):
    HIGHLIGHTS = "highlights"

    __str__ = str.__str__


TypeHighlightsOrStr: TypeAlias = Annotated[TypeHighlights | str, open_enum_validator(TypeHighlights)]
