from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeveloperSearchErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeveloperSearchError:
    def map(self, status_code: int, content: bytes) -> DeveloperSearchErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


developer_search_error_mapper: Final[ErrorMapper[DeveloperSearchErrorBody]] = _DeveloperSearchError()
