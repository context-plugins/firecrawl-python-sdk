from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRawHtml(str, Enum):
    RAW_HTML = "rawHtml"

    __str__ = str.__str__


TypeRawHtmlOrStr: TypeAlias = Annotated[TypeRawHtml | str, open_enum_validator(TypeRawHtml)]
