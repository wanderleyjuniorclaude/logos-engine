from logos_api.application.results import WorkflowResult
from logos_api.application.workflows import DevotionalWorkflow
from logos_api.domain.project import Project


class Maestro:
    def __init__(self, workflow: DevotionalWorkflow | None = None) -> None:
        self._workflow = workflow or DevotionalWorkflow()

    def execute(self, project: Project) -> WorkflowResult:
        return self._workflow.execute(project)
