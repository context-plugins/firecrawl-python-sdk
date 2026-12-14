from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeHtml(str, Enum):
    HTML = "html"

    __str__ = str.__str__


TypeHtmlOrStr: TypeAlias = Annotated[TypeHtml | str, open_enum_validator(TypeHtml)]
