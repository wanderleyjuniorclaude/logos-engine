from pydantic import BaseModel, ConfigDict, Field

from logos_api.application.agents.author import AuthoredDraft


class EditedDraft(BaseModel):
    model_config = ConfigDict(frozen=True)

    content: str = Field(min_length=1)


class Editor:
    def edit(self, draft: AuthoredDraft) -> EditedDraft:
        return EditedDraft(content=draft.body.strip())
