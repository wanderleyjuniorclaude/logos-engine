import pytest
from pydantic import ValidationError

from logos_api.application import DevotionalWorkflow, Maestro
from logos_api.application.agents import Author, Editor, Exegeta
from logos_api.domain import Audience, Passage, Project


def make_project() -> Project:
    return Project(
        title="Esperanca no caminho",
        passage=Passage(book="Salmos", chapter=23, verse_start=1, verse_end=3),
        audience=Audience.ADULTS,
    )


def test_maestro_executes_devotional_workflow_successfully() -> None:
    project = make_project()

    result = Maestro().execute(project)

    assert result.success
    assert result.content != ""
    assert "Salmos 23:1-3" in result.content


def test_devotional_workflow_executes_all_steps() -> None:
    result = DevotionalWorkflow().execute(make_project())

    assert result.success is True
    assert "Texto devocional simulado" in result.content


def test_exegeta_returns_exegesis_stub() -> None:
    exegesis = Exegeta().analyze(make_project())

    assert exegesis.passage_reference == "Salmos 23:1-3"
    assert exegesis.summary != ""


def test_author_returns_authored_stub() -> None:
    project = make_project()
    exegesis = Exegeta().analyze(project)

    draft = Author().write(project, exegesis)

    assert draft.title == project.title
    assert draft.body != ""


def test_editor_returns_edited_content() -> None:
    project = make_project()
    exegesis = Exegeta().analyze(project)
    draft = Author().write(project, exegesis)

    edited = Editor().edit(draft)

    assert edited.content == draft.body.strip()


def test_passage_is_a_validated_value_object() -> None:
    with pytest.raises(ValidationError):
        Passage(book="Salmos", chapter=23, verse_start=4, verse_end=1)
