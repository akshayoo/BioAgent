from typing import Any
from pydantic import BaseModel, Field
from bioagent_agent.providers.enum import Providers


class ModelConfig(BaseModel):
    providers: Providers
    model: str = Field(min_length=1)

    temperature: float = Field(default=0.2, ge=0.0)
    top_p: float = Field(default=0.75, ge=0.0, le=1.0)
    max_tokens: int = Field(default=1050, gt=0)
    streaming: bool = True

    timeout: float = Field(default=60.0, ge=2.0)
    max_retries: int = Field(default=2, ge=0)

    provider_options: dict[str, Any] = Field(default_factory=dict)
