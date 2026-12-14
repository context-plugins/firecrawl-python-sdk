from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_parser_parse_options import ModeParserParseOptions, ModeParserParseOptionsOrStr
from .enums.type_pdf import TypePdfOrStr


class ParserParseOptions(SdkBaseModel):
    type_: TypePdfOrStr = Field(alias="type")
    mode: ModeParserParseOptionsOrStr = ModeParserParseOptions.AUTO
    """PDF parsing mode. "fast": text-only extraction. "auto": text-first with OCR fallback. "ocr": OCR on every
    page."""

    max_pages: Optional[int] = Field(default=UNSET, alias="maxPages")
    """Maximum number of pages to parse from the PDF."""


class ParserParseOptionsDict(TypedDict):
    type_: TypePdfOrStr
    mode: NotRequired[ModeParserParseOptionsOrStr]
    max_pages: NotRequired[int]
