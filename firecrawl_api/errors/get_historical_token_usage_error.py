from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.team_token_usage_historical500_error1 import TeamTokenUsageHistorical500Error1

GetHistoricalTokenUsageErrorBody: TypeAlias = TeamTokenUsageHistorical500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetHistoricalTokenUsageError:
    def map(self, status_code: int, content: bytes) -> GetHistoricalTokenUsageErrorBody:
        match status_code:
            case 500:
                return decode_json[TeamTokenUsageHistorical500Error1](content)
            case _:
                return RawError(status_code, content)


get_historical_token_usage_error_mapper: Final[
    ErrorMapper[GetHistoricalTokenUsageErrorBody]
] = _GetHistoricalTokenUsageError()
