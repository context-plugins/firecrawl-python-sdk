from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeParserParseOptions(str, Enum):
    """PDF parsing mode. "fast": text-only extraction. "auto": text-first with OCR fallback. "ocr": OCR on every
    page."""

    FAST = "fast"
    AUTO = "auto"
    OCR = "ocr"

    __str__ = str.__str__


ModeParserParseOptionsOrStr: TypeAlias = Annotated[
    ModeParserParseOptions | str, open_enum_validator(ModeParserParseOptions)
]
