from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.interact402_error_model import Interact402ErrorModel

CreateBrowserSessionErrorBody: TypeAlias = Interact402ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CreateBrowserSessionError:
    def map(self, status_code: int, content: bytes) -> CreateBrowserSessionErrorBody:
        match status_code:
            case 402:
                return decode_json[Interact402ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_browser_session_error_mapper: Final[ErrorMapper[CreateBrowserSessionErrorBody]] = _CreateBrowserSessionError()
