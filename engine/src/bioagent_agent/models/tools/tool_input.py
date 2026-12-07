from pathlib import Path
from typing import Any
from pydantic import BaseModel, Field


class ToolInput(BaseModel):
    files: list[Path] = Field(default_factory=list)
    directories: list[Path] = Field(default_factory=list)
    parameters: dict[str, Any] = Field(default_factory=dict)
