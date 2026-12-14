from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.format import Format, FormatOrStr
from .enums.type_generate_pdf import TypeGeneratePdfOrStr


class GeneratePdf(SdkBaseModel):
    type_: TypeGeneratePdfOrStr = Field(alias="type")
    """Generate a PDF of the current page. The PDF will be returned in the ``actions.pdfs`` array of the response."""

    format: FormatOrStr = Format.LETTER
    """The page size of the resulting PDF"""

    landscape: bool = False
    """Whether to generate the PDF in landscape orientation"""

    scale: float = 1.0
    """The scale multiplier of the resulting PDF"""


class GeneratePdfDict(TypedDict):
    type_: TypeGeneratePdfOrStr
    format: NotRequired[FormatOrStr]
    landscape: NotRequired[bool]
    scale: NotRequired[float]
