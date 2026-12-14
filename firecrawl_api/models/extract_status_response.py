from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_extract_status_response import StatusExtractStatusResponseOrStr


class ExtractStatusResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[dict[str, Any]] = UNSET
    status: Optional[StatusExtractStatusResponseOrStr] = UNSET
    """The current status of the extract job"""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    tokens_used: Optional[int] = Field(default=UNSET, alias="tokensUsed")
    """The number of tokens used by the extract job. Only available if the job is completed."""


class ExtractStatusResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[dict[str, Any]]
    status: NotRequired[StatusExtractStatusResponseOrStr]
    expires_at: NotRequired[RFC3339DateTime]
    tokens_used: NotRequired[int]
