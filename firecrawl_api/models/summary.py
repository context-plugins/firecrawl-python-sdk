from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_summary import TypeSummaryOrStr


class Summary(SdkBaseModel):
    type_: TypeSummaryOrStr = Field(alias="type")


class SummaryDict(TypedDict):
    type_: TypeSummaryOrStr
