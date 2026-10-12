from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateThreatProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateThreatProtectionError:
    def map(self, status_code: int, content: bytes) -> UpdateThreatProtectionErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_threat_protection_error_mapper: Final[
    ErrorMapper[UpdateThreatProtectionErrorBody]
] = _UpdateThreatProtectionError()
