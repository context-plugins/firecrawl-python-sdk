from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDeveloperSearchResult(str, Enum):
    """Result kind."""

    DOC = "doc"
    ISSUE = "issue"
    PULL_REQUEST = "pull_request"
    README = "readme"

    __str__ = str.__str__


TypeDeveloperSearchResultOrStr: TypeAlias = Annotated[
    TypeDeveloperSearchResult | str, open_enum_validator(TypeDeveloperSearchResult)
]
