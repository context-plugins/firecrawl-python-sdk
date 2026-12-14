from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_team_credit_usage_response import DataTeamCreditUsageResponse, DataTeamCreditUsageResponseDict


class TeamCreditUsageResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataTeamCreditUsageResponse] = UNSET


class TeamCreditUsageResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataTeamCreditUsageResponseDict]
