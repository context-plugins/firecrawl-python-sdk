from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.agent402_error1 import Agent402Error1
from ..models.agent429_error1 import Agent429Error1

StartAgentErrorBody: TypeAlias = Agent402Error1 | Agent429Error1 | RawError


@dataclass(frozen=True, slots=True)
class _StartAgentError:
    def map(self, status_code: int, content: bytes) -> StartAgentErrorBody:
        match status_code:
            case 402:
                return decode_json[Agent402Error1](content)
            case 429:
                return decode_json[Agent429Error1](content)
            case _:
                return RawError(status_code, content)


start_agent_error_mapper: Final[ErrorMapper[StartAgentErrorBody]] = _StartAgentError()
