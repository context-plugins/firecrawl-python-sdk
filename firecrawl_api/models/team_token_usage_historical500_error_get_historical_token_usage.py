from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TeamTokenUsageHistorical500ErrorGetHistoricalTokenUsage(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[str] = UNSET


class TeamTokenUsageHistorical500ErrorGetHistoricalTokenUsageDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[str]
