from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_json import TypeJsonOrStr


class Json(SdkBaseModel):
    type_: TypeJsonOrStr = Field(alias="type")
    schema_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="schema")
    """The schema to use for the JSON output. Must conform to `JSON Schema <https://json-schema.org/>`__."""

    prompt: Optional[str] = UNSET
    """The prompt to use for the JSON output"""


class JsonDict(TypedDict):
    type_: TypeJsonOrStr
    schema_value: NotRequired[dict[str, Any]]
    prompt: NotRequired[str]
