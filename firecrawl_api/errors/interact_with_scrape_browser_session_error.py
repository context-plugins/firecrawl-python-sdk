from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.scrape_interact400_error_interact_with_scrape_browser_session import (
    ScrapeInteract400ErrorInteractWithScrapeBrowserSession,
)
from ..models.scrape_interact402_error_interact_with_scrape_browser_session import (
    ScrapeInteract402ErrorInteractWithScrapeBrowserSession,
)
from ..models.scrape_interact403_error_model import ScrapeInteract403ErrorModel
from ..models.scrape_interact404_error_model import ScrapeInteract404ErrorModel
from ..models.scrape_interact409_error_interact_with_scrape_browser_session import (
    ScrapeInteract409ErrorInteractWithScrapeBrowserSession,
)
from ..models.scrape_interact410_error_interact_with_scrape_browser_session import (
    ScrapeInteract410ErrorInteractWithScrapeBrowserSession,
)
from ..models.scrape_interact429_error_interact_with_scrape_browser_session import (
    ScrapeInteract429ErrorInteractWithScrapeBrowserSession,
)
from ..models.scrape_interact502_error_interact_with_scrape_browser_session import (
    ScrapeInteract502ErrorInteractWithScrapeBrowserSession,
)

InteractWithScrapeBrowserSessionErrorBody: TypeAlias = (
    ScrapeInteract400ErrorInteractWithScrapeBrowserSession
    | ScrapeInteract402ErrorInteractWithScrapeBrowserSession
    | ScrapeInteract403ErrorModel
    | ScrapeInteract404ErrorModel
    | ScrapeInteract409ErrorInteractWithScrapeBrowserSession
    | ScrapeInteract410ErrorInteractWithScrapeBrowserSession
    | ScrapeInteract429ErrorInteractWithScrapeBrowserSession
    | ScrapeInteract502ErrorInteractWithScrapeBrowserSession
    | RawError
)


@dataclass(frozen=True, slots=True)
class _InteractWithScrapeBrowserSessionError:
    def map(self, status_code: int, content: bytes) -> InteractWithScrapeBrowserSessionErrorBody:
        match status_code:
            case 400:
                return decode_json[ScrapeInteract400ErrorInteractWithScrapeBrowserSession](content)
            case 402:
                return decode_json[ScrapeInteract402ErrorInteractWithScrapeBrowserSession](content)
            case 403:
                return decode_json[ScrapeInteract403ErrorModel](content)
            case 404:
                return decode_json[ScrapeInteract404ErrorModel](content)
            case 409:
                return decode_json[ScrapeInteract409ErrorInteractWithScrapeBrowserSession](content)
            case 410:
                return decode_json[ScrapeInteract410ErrorInteractWithScrapeBrowserSession](content)
            case 429:
                return decode_json[ScrapeInteract429ErrorInteractWithScrapeBrowserSession](content)
            case 502:
                return decode_json[ScrapeInteract502ErrorInteractWithScrapeBrowserSession](content)
            case _:
                return RawError(status_code, content)


interact_with_scrape_browser_session_error_mapper: Final[
    ErrorMapper[InteractWithScrapeBrowserSessionErrorBody]
] = _InteractWithScrapeBrowserSessionError()
