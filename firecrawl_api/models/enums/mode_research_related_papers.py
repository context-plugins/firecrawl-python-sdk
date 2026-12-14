from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeResearchRelatedPapers(str, Enum):
    SIMILAR = "similar"
    CITERS = "citers"
    REFERENCES = "references"

    __str__ = str.__str__


ModeResearchRelatedPapersOrStr: TypeAlias = Annotated[
    ModeResearchRelatedPapers | str, open_enum_validator(ModeResearchRelatedPapers)
]
