from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_write_text import TypeWriteTextOrStr


class WriteText(SdkBaseModel):
    type_: TypeWriteTextOrStr = Field(alias="type")
    """Write text into an input field, text area, or contenteditable element. Note: You must first focus the element
    using a 'click' action before writing. The text will be typed character by character to simulate keyboard input."""

    text: str
    """Text to type"""


class WriteTextDict(TypedDict):
    type_: TypeWriteTextOrStr
    text: str
