from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language import Language, LanguageOrStr


class ScrapeInteractRequest(SdkBaseModel):
    code: str
    """Code to execute in the scrape-bound browser sandbox"""

    language: LanguageOrStr = Language.NODE
    """Language of the code to execute. Use ``node`` for JavaScript or ``bash`` for agent-browser CLI commands."""

    timeout: int = 30
    """Execution timeout in seconds"""

    origin: Optional[str] = UNSET
    """Optional origin label used for execution telemetry"""


class ScrapeInteractRequestDict(TypedDict):
    code: str
    language: NotRequired[LanguageOrStr]
    timeout: NotRequired[int]
    origin: NotRequired[str]
