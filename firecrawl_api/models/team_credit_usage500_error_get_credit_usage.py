from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TeamCreditUsage500ErrorGetCreditUsage(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class TeamCreditUsage500ErrorGetCreditUsageDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
