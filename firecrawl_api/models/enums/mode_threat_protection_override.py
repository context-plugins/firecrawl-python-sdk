from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeThreatProtectionOverride(str, Enum):
    """URL scanning mode for this request. ``normal`` checks URLs against Google Web Risk (+2 credits per URL
    scanned)."""

    OFF = "off"
    NORMAL = "normal"

    __str__ = str.__str__


ModeThreatProtectionOverrideOrStr: TypeAlias = Annotated[
    ModeThreatProtectionOverride | str, open_enum_validator(ModeThreatProtectionOverride)
]
