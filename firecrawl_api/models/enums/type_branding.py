from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBranding(str, Enum):
    BRANDING = "branding"

    __str__ = str.__str__


TypeBrandingOrStr: TypeAlias = Annotated[TypeBranding | str, open_enum_validator(TypeBranding)]
