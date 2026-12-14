from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.model_agent_response import ModelAgentResponse, ModelAgentResponseOrStr
from .enums.status_agent_response import StatusAgentResponseOrStr


class AgentResponseGetAgentStatus(SdkBaseModel):
    success: Optional[bool] = UNSET
    status: Optional[StatusAgentResponseOrStr] = UNSET
    data: Optional[dict[str, Any]] = UNSET
    """The extracted data (only present when status is completed)"""

    model: ModelAgentResponseOrStr = ModelAgentResponse.SPARK_1_PRO
    """Model preset used for the agent run"""

    error: Optional[str] = UNSET
    """Error message (only present when status is failed)"""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    credits_used: Optional[float] = Field(default=UNSET, alias="creditsUsed")


class AgentResponseGetAgentStatusDict(TypedDict):
    success: NotRequired[bool]
    status: NotRequired[StatusAgentResponseOrStr]
    data: NotRequired[dict[str, Any]]
    model: NotRequired[ModelAgentResponseOrStr]
    error: NotRequired[str]
    expires_at: NotRequired[RFC3339DateTime]
    credits_used: NotRequired[float]
