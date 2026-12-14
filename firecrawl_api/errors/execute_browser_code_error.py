from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.interact_execute402_error_execute_browser_code import InteractExecute402ErrorExecuteBrowserCode

ExecuteBrowserCodeErrorBody: TypeAlias = InteractExecute402ErrorExecuteBrowserCode | RawError


@dataclass(frozen=True, slots=True)
class _ExecuteBrowserCodeError:
    def map(self, status_code: int, content: bytes) -> ExecuteBrowserCodeErrorBody:
        match status_code:
            case 402:
                return decode_json[InteractExecute402ErrorExecuteBrowserCode](content)
            case _:
                return RawError(status_code, content)


execute_browser_code_error_mapper: Final[ErrorMapper[ExecuteBrowserCodeErrorBody]] = _ExecuteBrowserCodeError()
