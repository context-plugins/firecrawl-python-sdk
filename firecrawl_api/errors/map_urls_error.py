from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.map402_error_map_urls import Map402ErrorMapUrls
from ..models.map429_error_map_urls import Map429ErrorMapUrls
from ..models.map500_error_map_urls import Map500ErrorMapUrls

MapUrlsErrorBody: TypeAlias = Map402ErrorMapUrls | Map429ErrorMapUrls | Map500ErrorMapUrls | RawError


@dataclass(frozen=True, slots=True)
class _MapUrlsError:
    def map(self, status_code: int, content: bytes) -> MapUrlsErrorBody:
        match status_code:
            case 402:
                return decode_json[Map402ErrorMapUrls](content)
            case 429:
                return decode_json[Map429ErrorMapUrls](content)
            case 500:
                return decode_json[Map500ErrorMapUrls](content)
            case _:
                return RawError(status_code, content)


map_urls_error_mapper: Final[ErrorMapper[MapUrlsErrorBody]] = _MapUrlsError()
