from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.support_proxy_error_response import SupportProxyErrorResponse

AskSupportAgentErrorBody: TypeAlias = SupportProxyErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _AskSupportAgentError:
    def map(self, status_code: int, content: bytes) -> AskSupportAgentErrorBody:
        match status_code:
            case 400 | 401 | 503 | 504:
                return decode_json[SupportProxyErrorResponse](content)
            case _:
                return RawError(status_code, content)


ask_support_agent_error_mapper: Final[ErrorMapper[AskSupportAgentErrorBody]] = _AskSupportAgentError()
