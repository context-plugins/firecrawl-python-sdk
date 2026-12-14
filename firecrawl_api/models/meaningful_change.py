from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.type_meaningful_change import TypeMeaningfulChangeOrStr


class MeaningfulChange(SdkBaseModel):
    type_: Optional[TypeMeaningfulChangeOrStr] = Field(default=UNSET, alias="type")
    before: OptionalNullable[str] = UNSET
    after: OptionalNullable[str] = UNSET
    reason: Optional[str] = UNSET


class MeaningfulChangeDict(TypedDict):
    type_: NotRequired[TypeMeaningfulChangeOrStr]
    before: NotRequired[str | None]
    after: NotRequired[str | None]
    reason: NotRequired[str]
