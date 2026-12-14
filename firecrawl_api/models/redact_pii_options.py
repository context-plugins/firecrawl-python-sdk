from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_redact_pii_options import ModeRedactPiiOptions, ModeRedactPiiOptionsOrStr
from .enums.redact_pii_entity import RedactPiiEntityOrStr
from .enums.replace_style import ReplaceStyle, ReplaceStyleOrStr


class RedactPiiOptions(SdkBaseModel):
    """Tuning options for PII redaction."""

    mode: ModeRedactPiiOptionsOrStr = ModeRedactPiiOptions.ACCURATE
    """Redaction strategy. ``accurate`` is model-only and optimized for precision, ``aggressive`` increases recall with
    additional heuristics, and ``fast`` uses heuristics without the model call."""

    entities: Optional[list[RedactPiiEntityOrStr]] = UNSET
    """Restrict redaction to these entity buckets. If omitted, all supported entities are redacted."""

    replace_style: ReplaceStyleOrStr = Field(default=ReplaceStyle.TAG, alias="replaceStyle")
    """``tag`` replaces spans with placeholders like ``<EMAIL>``, ``mask`` replaces characters with ``*``, and
    ``remove`` deletes the span text."""


class RedactPiiOptionsDict(TypedDict):
    mode: NotRequired[ModeRedactPiiOptionsOrStr]
    entities: NotRequired[list[RedactPiiEntityOrStr]]
    replace_style: NotRequired[ReplaceStyleOrStr]
