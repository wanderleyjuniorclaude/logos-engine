from pydantic import BaseModel, ConfigDict, Field

from logos_api.domain.audience import Audience
from logos_api.domain.passage import Passage


class Project(BaseModel):
    model_config = ConfigDict(frozen=True)

    title: str = Field(min_length=1)
    passage: Passage
    audience: Audience
    language: str = Field(default="pt-BR", min_length=2)
    theme: str | None = None
