from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetThreatProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetThreatProtectionError:
    def map(self, status_code: int, content: bytes) -> GetThreatProtectionErrorBody:
        match status_code:
            case 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_threat_protection_error_mapper: Final[ErrorMapper[GetThreatProtectionErrorBody]] = _GetThreatProtectionError()
