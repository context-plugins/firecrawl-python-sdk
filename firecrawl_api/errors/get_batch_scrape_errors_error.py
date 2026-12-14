from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.batch_scrape_errors402_error_get_batch_scrape_errors import BatchScrapeErrors402ErrorGetBatchScrapeErrors
from ..models.batch_scrape_errors429_error_get_batch_scrape_errors import BatchScrapeErrors429ErrorGetBatchScrapeErrors
from ..models.batch_scrape_errors500_error_get_batch_scrape_errors import BatchScrapeErrors500ErrorGetBatchScrapeErrors

GetBatchScrapeErrorsErrorBody: TypeAlias = (
    BatchScrapeErrors402ErrorGetBatchScrapeErrors
    | BatchScrapeErrors429ErrorGetBatchScrapeErrors
    | BatchScrapeErrors500ErrorGetBatchScrapeErrors
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetBatchScrapeErrorsError:
    def map(self, status_code: int, content: bytes) -> GetBatchScrapeErrorsErrorBody:
        match status_code:
            case 402:
                return decode_json[BatchScrapeErrors402ErrorGetBatchScrapeErrors](content)
            case 429:
                return decode_json[BatchScrapeErrors429ErrorGetBatchScrapeErrors](content)
            case 500:
                return decode_json[BatchScrapeErrors500ErrorGetBatchScrapeErrors](content)
            case _:
                return RawError(status_code, content)


get_batch_scrape_errors_error_mapper: Final[ErrorMapper[GetBatchScrapeErrorsErrorBody]] = _GetBatchScrapeErrorsError()
