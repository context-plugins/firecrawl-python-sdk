from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RunMonitorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RunMonitorError:
    def map(self, status_code: int, content: bytes) -> RunMonitorErrorBody:
        match status_code:
            case 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


run_monitor_error_mapper: Final[ErrorMapper[RunMonitorErrorBody]] = _RunMonitorError()
