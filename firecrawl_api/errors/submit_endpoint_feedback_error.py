from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.feedback_error_response import FeedbackErrorResponse

SubmitEndpointFeedbackErrorBody: TypeAlias = FeedbackErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _SubmitEndpointFeedbackError:
    def map(self, status_code: int, content: bytes) -> SubmitEndpointFeedbackErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 500:
                return decode_json[FeedbackErrorResponse](content)
            case _:
                return RawError(status_code, content)


submit_endpoint_feedback_error_mapper: Final[
    ErrorMapper[SubmitEndpointFeedbackErrorBody]
] = _SubmitEndpointFeedbackError()
