from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeExecuteJavaScript(str, Enum):
    """Execute JavaScript code on the page"""

    EXECUTE_JAVASCRIPT = "executeJavascript"

    __str__ = str.__str__


TypeExecuteJavaScriptOrStr: TypeAlias = Annotated[
    TypeExecuteJavaScript | str, open_enum_validator(TypeExecuteJavaScript)
]
