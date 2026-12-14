from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.agent402_error_start_agent import Agent402ErrorStartAgent
from ..models.agent429_error_start_agent import Agent429ErrorStartAgent

StartAgentErrorBody: TypeAlias = Agent402ErrorStartAgent | Agent429ErrorStartAgent | RawError


@dataclass(frozen=True, slots=True)
class _StartAgentError:
    def map(self, status_code: int, content: bytes) -> StartAgentErrorBody:
        match status_code:
            case 402:
                return decode_json[Agent402ErrorStartAgent](content)
            case 429:
                return decode_json[Agent429ErrorStartAgent](content)
            case _:
                return RawError(status_code, content)


start_agent_error_mapper: Final[ErrorMapper[StartAgentErrorBody]] = _StartAgentError()
