from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeScreenshot(str, Enum):
    SCREENSHOT = "screenshot"

    __str__ = str.__str__


TypeScreenshotOrStr: TypeAlias = Annotated[TypeScreenshot | str, open_enum_validator(TypeScreenshot)]
