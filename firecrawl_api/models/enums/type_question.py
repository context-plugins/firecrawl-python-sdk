from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeQuestion(str, Enum):
    QUESTION = "question"

    __str__ = str.__str__


TypeQuestionOrStr: TypeAlias = Annotated[TypeQuestion | str, open_enum_validator(TypeQuestion)]
