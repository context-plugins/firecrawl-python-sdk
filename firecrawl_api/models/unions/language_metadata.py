from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

LanguageMetadata: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Language extracted from the page, can be a string or array of strings"""

LanguageMetadataDict: TypeAlias = str | list[str]
