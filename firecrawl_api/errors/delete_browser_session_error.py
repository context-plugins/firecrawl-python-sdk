from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.interact402_error1 import Interact402Error1

DeleteBrowserSessionErrorBody: TypeAlias = Interact402Error1 | RawError


@dataclass(frozen=True, slots=True)
class _DeleteBrowserSessionError:
    def map(self, status_code: int, content: bytes) -> DeleteBrowserSessionErrorBody:
        match status_code:
            case 402:
                return decode_json[Interact402Error1](content)
            case _:
                return RawError(status_code, content)


delete_browser_session_error_mapper: Final[ErrorMapper[DeleteBrowserSessionErrorBody]] = _DeleteBrowserSessionError()
