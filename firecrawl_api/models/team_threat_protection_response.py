from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_team_threat_protection_response import DataTeamThreatProtectionResponse, DataTeamThreatProtectionResponseDict


class TeamThreatProtectionResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataTeamThreatProtectionResponse] = UNSET


class TeamThreatProtectionResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataTeamThreatProtectionResponseDict]
