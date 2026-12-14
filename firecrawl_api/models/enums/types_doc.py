from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypesDoc(str, Enum):
    DOC = "doc"
    ISSUE = "issue"
    PULL_REQUEST = "pull_request"
    README = "readme"

    __str__ = str.__str__


TypesDocOrStr: TypeAlias = Annotated[TypesDoc | str, open_enum_validator(TypesDoc)]
