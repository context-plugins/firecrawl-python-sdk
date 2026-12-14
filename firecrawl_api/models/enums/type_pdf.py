from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePdf(str, Enum):
    PDF = "pdf"

    __str__ = str.__str__


TypePdfOrStr: TypeAlias = Annotated[TypePdf | str, open_enum_validator(TypePdf)]
