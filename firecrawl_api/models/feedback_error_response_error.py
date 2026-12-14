from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeedbackErrorResponseError(SdkBaseModel):
    success: bool
    error: str
    feedback_error_code: Optional[str] = Field(default=UNSET, alias="feedbackErrorCode")
    details: Optional[list[dict[str, Any]]] = UNSET


class FeedbackErrorResponseErrorDict(TypedDict):
    success: bool
    error: str
    feedback_error_code: NotRequired[str]
    details: NotRequired[list[dict[str, Any]]]
