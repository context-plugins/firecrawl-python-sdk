from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .period_team_token_usage_historical_response import (
    PeriodTeamTokenUsageHistoricalResponse,
    PeriodTeamTokenUsageHistoricalResponseDict,
)


class TeamTokenUsageHistoricalResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    periods: Optional[list[PeriodTeamTokenUsageHistoricalResponse]] = UNSET


class TeamTokenUsageHistoricalResponseDict(TypedDict):
    success: NotRequired[bool]
    periods: NotRequired[list[PeriodTeamTokenUsageHistoricalResponseDict]]
