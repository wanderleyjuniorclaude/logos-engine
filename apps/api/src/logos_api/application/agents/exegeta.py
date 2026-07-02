from pydantic import BaseModel, ConfigDict, Field

from logos_api.domain.project import Project


class ExegesisDraft(BaseModel):
    model_config = ConfigDict(frozen=True)

    passage_reference: str
    summary: str = Field(min_length=1)


class Exegeta:
    def analyze(self, project: Project) -> ExegesisDraft:
        return ExegesisDraft(
            passage_reference=project.passage.reference(),
            summary=(
                "Analise exegetica simulada para "
                f"{project.passage.reference()}."
            ),
        )
