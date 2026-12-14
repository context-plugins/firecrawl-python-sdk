from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_pdf import TypePdfOrStr


class Pdf(SdkBaseModel):
    type_: TypePdfOrStr = Field(alias="type")


class PdfDict(TypedDict):
    type_: TypePdfOrStr
