from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeResearch(str, Enum):
    RESEARCH = "research"

    __str__ = str.__str__


TypeResearchOrStr: TypeAlias = Annotated[TypeResearch | str, open_enum_validator(TypeResearch)]
