from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_team_token_usage_response import DataTeamTokenUsageResponse, DataTeamTokenUsageResponseDict


class TeamTokenUsageResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataTeamTokenUsageResponse] = UNSET


class TeamTokenUsageResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataTeamTokenUsageResponseDict]
