from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeScreenshotScrapeOptions(str, Enum):
    """Take a screenshot. The links will be in the response's ``actions.screenshots`` array."""

    SCREENSHOT = "screenshot"

    __str__ = str.__str__


TypeScreenshotScrapeOptionsOrStr: TypeAlias = Annotated[
    TypeScreenshotScrapeOptions | str, open_enum_validator(TypeScreenshotScrapeOptions)
]
