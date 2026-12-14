from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl404_error_cancel_crawl import Crawl404ErrorCancelCrawl
from ..models.crawl500_error_model import Crawl500ErrorModel

CancelCrawlErrorBody: TypeAlias = Crawl404ErrorCancelCrawl | Crawl500ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CancelCrawlError:
    def map(self, status_code: int, content: bytes) -> CancelCrawlErrorBody:
        match status_code:
            case 404:
                return decode_json[Crawl404ErrorCancelCrawl](content)
            case 500:
                return decode_json[Crawl500ErrorModel](content)
            case _:
                return RawError(status_code, content)


cancel_crawl_error_mapper: Final[ErrorMapper[CancelCrawlErrorBody]] = _CancelCrawlError()
