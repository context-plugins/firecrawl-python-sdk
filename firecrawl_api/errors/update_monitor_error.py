from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateMonitorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateMonitorError:
    def map(self, status_code: int, content: bytes) -> UpdateMonitorErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_monitor_error_mapper: Final[ErrorMapper[UpdateMonitorErrorBody]] = _UpdateMonitorError()
