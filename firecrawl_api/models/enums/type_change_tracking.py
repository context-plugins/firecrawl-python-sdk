from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeChangeTracking(str, Enum):
    CHANGE_TRACKING = "changeTracking"

    __str__ = str.__str__


TypeChangeTrackingOrStr: TypeAlias = Annotated[TypeChangeTracking | str, open_enum_validator(TypeChangeTracking)]
