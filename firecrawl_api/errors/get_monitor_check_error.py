from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetMonitorCheckErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetMonitorCheckError:
    def map(self, status_code: int, content: bytes) -> GetMonitorCheckErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_monitor_check_error_mapper: Final[ErrorMapper[GetMonitorCheckErrorBody]] = _GetMonitorCheckError()
