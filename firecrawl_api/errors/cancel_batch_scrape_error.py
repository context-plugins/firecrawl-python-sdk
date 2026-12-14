from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.batch_scrape404_error_cancel_batch_scrape import BatchScrape404ErrorCancelBatchScrape
from ..models.batch_scrape500_error_model import BatchScrape500ErrorModel

CancelBatchScrapeErrorBody: TypeAlias = BatchScrape404ErrorCancelBatchScrape | BatchScrape500ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CancelBatchScrapeError:
    def map(self, status_code: int, content: bytes) -> CancelBatchScrapeErrorBody:
        match status_code:
            case 404:
                return decode_json[BatchScrape404ErrorCancelBatchScrape](content)
            case 500:
                return decode_json[BatchScrape500ErrorModel](content)
            case _:
                return RawError(status_code, content)


cancel_batch_scrape_error_mapper: Final[ErrorMapper[CancelBatchScrapeErrorBody]] = _CancelBatchScrapeError()
