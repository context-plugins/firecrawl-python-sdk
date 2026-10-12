from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeveloperSearchPostErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeveloperSearchPostError:
    def map(self, status_code: int, content: bytes) -> DeveloperSearchPostErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


developer_search_post_error_mapper: Final[ErrorMapper[DeveloperSearchPostErrorBody]] = _DeveloperSearchPostError()
