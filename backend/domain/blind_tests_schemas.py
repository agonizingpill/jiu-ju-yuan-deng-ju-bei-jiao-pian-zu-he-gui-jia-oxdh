from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Code = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=64)]
Reel = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]

class OpenBlindTest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Code
    reels: Annotated[list[Reel], Field(min_length=1, max_length=32)]
    error_limit: Annotated[float, Field(gt=0, allow_inf_nan=False)]


class EvaluateBlindTest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Code


class RecordVerdict(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Code
    token: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
