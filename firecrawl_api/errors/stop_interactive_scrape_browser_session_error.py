from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.scrape_interact403_error_model import ScrapeInteract403ErrorModel
from ..models.scrape_interact404_error_model import ScrapeInteract404ErrorModel

StopInteractiveScrapeBrowserSessionErrorBody: TypeAlias = (
    ScrapeInteract403ErrorModel | ScrapeInteract404ErrorModel | RawError
)


@dataclass(frozen=True, slots=True)
class _StopInteractiveScrapeBrowserSessionError:
    def map(self, status_code: int, content: bytes) -> StopInteractiveScrapeBrowserSessionErrorBody:
        match status_code:
            case 403:
                return decode_json[ScrapeInteract403ErrorModel](content)
            case 404:
                return decode_json[ScrapeInteract404ErrorModel](content)
            case _:
                return RawError(status_code, content)


stop_interactive_scrape_browser_session_error_mapper: Final[
    ErrorMapper[StopInteractiveScrapeBrowserSessionErrorBody]
] = _StopInteractiveScrapeBrowserSessionError()
