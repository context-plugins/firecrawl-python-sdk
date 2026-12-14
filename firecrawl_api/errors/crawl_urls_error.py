from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl402_error_model import Crawl402ErrorModel
from ..models.crawl429_error_model import Crawl429ErrorModel
from ..models.crawl500_error_model import Crawl500ErrorModel

CrawlUrlsErrorBody: TypeAlias = Crawl402ErrorModel | Crawl429ErrorModel | Crawl500ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CrawlUrlsError:
    def map(self, status_code: int, content: bytes) -> CrawlUrlsErrorBody:
        match status_code:
            case 402:
                return decode_json[Crawl402ErrorModel](content)
            case 429:
                return decode_json[Crawl429ErrorModel](content)
            case 500:
                return decode_json[Crawl500ErrorModel](content)
            case _:
                return RawError(status_code, content)


crawl_urls_error_mapper: Final[ErrorMapper[CrawlUrlsErrorBody]] = _CrawlUrlsError()
