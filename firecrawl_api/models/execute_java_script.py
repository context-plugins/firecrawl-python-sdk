from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_execute_java_script import TypeExecuteJavaScriptOrStr


class ExecuteJavaScript(SdkBaseModel):
    type_: TypeExecuteJavaScriptOrStr = Field(alias="type")
    """Execute JavaScript code on the page"""

    script: str
    """JavaScript code to execute"""


class ExecuteJavaScriptDict(TypedDict):
    type_: TypeExecuteJavaScriptOrStr
    script: str
