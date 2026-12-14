from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_wait_for_element import TypeWaitForElementOrStr


class WaitForElement(SdkBaseModel):
    type_: TypeWaitForElementOrStr = Field(alias="type")
    """Wait for a specific element to appear"""

    selector: str
    """CSS selector to wait for"""


class WaitForElementDict(TypedDict):
    type_: TypeWaitForElementOrStr
    selector: str
