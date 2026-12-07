from pathlib import Path
from typing import Any
from pydantic import BaseModel, Field


class ToolOutput(BaseModel):
    files: list[Path] = Field(default_factory=list)
    directories: list[Path] = Field(default_factory=list)
    metrics: dict[str, Any] = Field(default_factory=dict)
    metadata: dict[str, Any] = Field(default_factory=dict)
