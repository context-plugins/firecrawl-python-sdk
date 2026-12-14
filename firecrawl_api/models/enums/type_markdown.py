from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMarkdown(str, Enum):
    MARKDOWN = "markdown"

    __str__ = str.__str__


TypeMarkdownOrStr: TypeAlias = Annotated[TypeMarkdown | str, open_enum_validator(TypeMarkdown)]
