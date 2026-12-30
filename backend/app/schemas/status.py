from typing import Literal

from pydantic import BaseModel


class Health(BaseModel):
    status: Literal["ok"] = "ok"


class Info(BaseModel):
    name: str = "DeepShield AI"
    detection: Literal["not_implemented"] = "not_implemented"
    agents: Literal["not_implemented"] = "not_implemented"


class Error(BaseModel):
    error: str
