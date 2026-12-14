from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_research import TypeResearchOrStr


class Research(SdkBaseModel):
    type_: TypeResearchOrStr = Field(alias="type")


class ResearchDict(TypedDict):
    type_: TypeResearchOrStr
