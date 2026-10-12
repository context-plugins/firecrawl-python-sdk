from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.map402_error1 import Map402Error1
from ..models.map429_error1 import Map429Error1
from ..models.map500_error1 import Map500Error1

MapUrlsErrorBody: TypeAlias = Map402Error1 | Map429Error1 | Map500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _MapUrlsError:
    def map(self, status_code: int, content: bytes) -> MapUrlsErrorBody:
        match status_code:
            case 402:
                return decode_json[Map402Error1](content)
            case 429:
                return decode_json[Map429Error1](content)
            case 500:
                return decode_json[Map500Error1](content)
            case _:
                return RawError(status_code, content)


map_urls_error_mapper: Final[ErrorMapper[MapUrlsErrorBody]] = _MapUrlsError()
