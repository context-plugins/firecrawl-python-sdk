from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_parser import ModeParser, ModeParserOrStr
from .enums.type_pdf import TypePdfOrStr


class Parser(SdkBaseModel):
    type_: TypePdfOrStr = Field(alias="type")
    mode: ModeParserOrStr = ModeParser.AUTO
    """PDF parsing mode. "fast": text-based extraction only (embedded text, fastest). "auto" (default): attempts fast
    extraction first, falls back to OCR if needed. "ocr": forces OCR parsing on every page."""

    max_pages: Optional[int] = Field(default=UNSET, alias="maxPages")
    """Maximum number of pages to parse from the PDF. Must be a positive integer up to 10000."""


class ParserDict(TypedDict):
    type_: TypePdfOrStr
    mode: NotRequired[ModeParserOrStr]
    max_pages: NotRequired[int]
