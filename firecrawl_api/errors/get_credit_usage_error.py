from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.team_credit_usage404_error1 import TeamCreditUsage404Error1
from ..models.team_credit_usage500_error1 import TeamCreditUsage500Error1

GetCreditUsageErrorBody: TypeAlias = TeamCreditUsage404Error1 | TeamCreditUsage500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetCreditUsageError:
    def map(self, status_code: int, content: bytes) -> GetCreditUsageErrorBody:
        match status_code:
            case 404:
                return decode_json[TeamCreditUsage404Error1](content)
            case 500:
                return decode_json[TeamCreditUsage500Error1](content)
            case _:
                return RawError(status_code, content)


get_credit_usage_error_mapper: Final[ErrorMapper[GetCreditUsageErrorBody]] = _GetCreditUsageError()
