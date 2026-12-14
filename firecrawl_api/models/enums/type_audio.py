from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAudio(str, Enum):
    AUDIO = "audio"

    __str__ = str.__str__


TypeAudioOrStr: TypeAlias = Annotated[TypeAudio | str, open_enum_validator(TypeAudio)]
