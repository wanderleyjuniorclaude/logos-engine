from pydantic import BaseModel, ConfigDict, Field

from logos_api.application.agents.exegeta import ExegesisDraft
from logos_api.domain.project import Project


class AuthoredDraft(BaseModel):
    model_config = ConfigDict(frozen=True)

    title: str = Field(min_length=1)
    body: str = Field(min_length=1)


class Author:
    def write(self, project: Project, exegesis: ExegesisDraft) -> AuthoredDraft:
        return AuthoredDraft(
            title=project.title,
            body=(
                f"{project.title}\n\n"
                f"Texto devocional simulado para {project.audience.value}, "
                f"baseado em {exegesis.passage_reference}.\n\n"
                f"{exegesis.summary}"
            ),
        )
