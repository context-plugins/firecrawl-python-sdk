from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeLinks(str, Enum):
    LINKS = "links"

    __str__ = str.__str__


TypeLinksOrStr: TypeAlias = Annotated[TypeLinks | str, open_enum_validator(TypeLinks)]
