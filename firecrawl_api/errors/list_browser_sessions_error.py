from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.interact402_error_model import Interact402ErrorModel

ListBrowserSessionsErrorBody: TypeAlias = Interact402ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ListBrowserSessionsError:
    def map(self, status_code: int, content: bytes) -> ListBrowserSessionsErrorBody:
        match status_code:
            case 402:
                return decode_json[Interact402ErrorModel](content)
            case _:
                return RawError(status_code, content)


list_browser_sessions_error_mapper: Final[ErrorMapper[ListBrowserSessionsErrorBody]] = _ListBrowserSessionsError()
