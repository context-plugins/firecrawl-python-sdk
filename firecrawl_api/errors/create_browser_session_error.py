from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.interact402_error1 import Interact402Error1

CreateBrowserSessionErrorBody: TypeAlias = Interact402Error1 | RawError


@dataclass(frozen=True, slots=True)
class _CreateBrowserSessionError:
    def map(self, status_code: int, content: bytes) -> CreateBrowserSessionErrorBody:
        match status_code:
            case 402:
                return decode_json[Interact402Error1](content)
            case _:
                return RawError(status_code, content)


create_browser_session_error_mapper: Final[ErrorMapper[CreateBrowserSessionErrorBody]] = _CreateBrowserSessionError()
