from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.extract400_error_extract_data import Extract400ErrorExtractData
from ..models.extract500_error_extract_data import Extract500ErrorExtractData

ExtractDataErrorBody: TypeAlias = Extract400ErrorExtractData | Extract500ErrorExtractData | RawError


@dataclass(frozen=True, slots=True)
class _ExtractDataError:
    def map(self, status_code: int, content: bytes) -> ExtractDataErrorBody:
        match status_code:
            case 400:
                return decode_json[Extract400ErrorExtractData](content)
            case 500:
                return decode_json[Extract500ErrorExtractData](content)
            case _:
                return RawError(status_code, content)


extract_data_error_mapper: Final[ErrorMapper[ExtractDataErrorBody]] = _ExtractDataError()
