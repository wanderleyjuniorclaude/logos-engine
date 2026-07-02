from logos_api.application.agents import Author, Editor, Exegeta
from logos_api.application.results import WorkflowResult
from logos_api.domain.project import Project


class DevotionalWorkflow:
    def __init__(
        self,
        exegeta: Exegeta | None = None,
        author: Author | None = None,
        editor: Editor | None = None,
    ) -> None:
        self._exegeta = exegeta or Exegeta()
        self._author = author or Author()
        self._editor = editor or Editor()

    def execute(self, project: Project) -> WorkflowResult:
        exegesis = self._exegeta.analyze(project)
        draft = self._author.write(project, exegesis)
        edited = self._editor.edit(draft)

        return WorkflowResult(success=True, content=edited.content)
