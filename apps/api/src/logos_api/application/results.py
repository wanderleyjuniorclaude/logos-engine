from pydantic import BaseModel, ConfigDict, Field


class WorkflowResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    success: bool
    content: str = Field(default="")
    errors: tuple[str, ...] = Field(default_factory=tuple)
