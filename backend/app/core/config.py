import os
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Settings(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)
    log_level: Literal["INFO", "WARNING", "ERROR"] = "INFO"


def load_settings() -> Settings:
    return Settings.model_validate(
        {"log_level": os.getenv("DEEPSHIELD_LOG_LEVEL", "INFO")}
    )
