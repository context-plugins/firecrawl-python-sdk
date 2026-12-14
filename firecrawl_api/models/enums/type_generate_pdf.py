from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGeneratePdf(str, Enum):
    """Generate a PDF of the current page. The PDF will be returned in the ``actions.pdfs`` array of the response."""

    PDF = "pdf"

    __str__ = str.__str__


TypeGeneratePdfOrStr: TypeAlias = Annotated[TypeGeneratePdf | str, open_enum_validator(TypeGeneratePdf)]
