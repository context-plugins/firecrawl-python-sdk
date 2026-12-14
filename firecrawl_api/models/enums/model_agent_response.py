from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelAgentResponse(str, Enum):
    """Model preset used for the agent run"""

    SPARK_1_PRO = "spark-1-pro"
    SPARK_1_MINI = "spark-1-mini"

    __str__ = str.__str__


ModelAgentResponseOrStr: TypeAlias = Annotated[ModelAgentResponse | str, open_enum_validator(ModelAgentResponse)]
