from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWeb(str, Enum):
    WEB = "web"

    __str__ = str.__str__


TypeWebOrStr: TypeAlias = Annotated[TypeWeb | str, open_enum_validator(TypeWeb)]
