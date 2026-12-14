from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

AnyOtherMetadata: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Other metadata extracted from HTML, can be a string or array of strings"""

AnyOtherMetadataDict: TypeAlias = str | list[str]
