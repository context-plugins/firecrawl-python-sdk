from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..redact_pii_options import RedactPiiOptions, RedactPiiOptionsDict

RedactPii: TypeAlias = Annotated[bool | RedactPiiOptions | Unknown, Field(union_mode="left_to_right")]
"""Redact personally identifiable information from returned markdown. Pass ``true`` to use defaults, or an object to
tune mode, entities, and replacement style."""

RedactPiiDict: TypeAlias = bool | RedactPiiOptionsDict
