from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSummary(str, Enum):
    SUMMARY = "summary"

    __str__ = str.__str__


TypeSummaryOrStr: TypeAlias = Annotated[TypeSummary | str, open_enum_validator(TypeSummary)]
