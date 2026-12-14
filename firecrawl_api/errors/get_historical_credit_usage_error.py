from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.team_credit_usage_historical500_error_get_historical_credit_usage import (
    TeamCreditUsageHistorical500ErrorGetHistoricalCreditUsage,
)

GetHistoricalCreditUsageErrorBody: TypeAlias = TeamCreditUsageHistorical500ErrorGetHistoricalCreditUsage | RawError


@dataclass(frozen=True, slots=True)
class _GetHistoricalCreditUsageError:
    def map(self, status_code: int, content: bytes) -> GetHistoricalCreditUsageErrorBody:
        match status_code:
            case 500:
                return decode_json[TeamCreditUsageHistorical500ErrorGetHistoricalCreditUsage](content)
            case _:
                return RawError(status_code, content)


get_historical_credit_usage_error_mapper: Final[
    ErrorMapper[GetHistoricalCreditUsageErrorBody]
] = _GetHistoricalCreditUsageError()
