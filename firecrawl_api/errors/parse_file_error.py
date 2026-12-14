from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.parse400_error_parse_file import Parse400ErrorParseFile
from ..models.parse402_error_parse_file import Parse402ErrorParseFile
from ..models.parse429_error_parse_file import Parse429ErrorParseFile
from ..models.parse500_error_parse_file import Parse500ErrorParseFile

ParseFileErrorBody: TypeAlias = (
    Parse400ErrorParseFile | Parse402ErrorParseFile | Parse429ErrorParseFile | Parse500ErrorParseFile | RawError
)


@dataclass(frozen=True, slots=True)
class _ParseFileError:
    def map(self, status_code: int, content: bytes) -> ParseFileErrorBody:
        match status_code:
            case 400:
                return decode_json[Parse400ErrorParseFile](content)
            case 402:
                return decode_json[Parse402ErrorParseFile](content)
            case 429:
                return decode_json[Parse429ErrorParseFile](content)
            case 500:
                return decode_json[Parse500ErrorParseFile](content)
            case _:
                return RawError(status_code, content)


parse_file_error_mapper: Final[ErrorMapper[ParseFileErrorBody]] = _ParseFileError()
