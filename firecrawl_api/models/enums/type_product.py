from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeProduct(str, Enum):
    PRODUCT = "product"

    __str__ = str.__str__


TypeProductOrStr: TypeAlias = Annotated[TypeProduct | str, open_enum_validator(TypeProduct)]
