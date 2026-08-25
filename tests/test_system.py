from app.agents.generator import generate_lesson
from app.agents.evaluator import evaluate_lesson
from app.graph import build_graph


def test_generator():

    lesson = generate_lesson(
        "Introduction to RAG"
    )

    assert lesson
    assert len(lesson) > 100


def test_evaluator_rejects_bad_lesson():

    bad_lesson = """
    RAG is a type of encryption that guarantees
    that AI answers are always correct.

    Embeddings are encrypted passwords.

    There is no example.
    """

    evaluation = evaluate_lesson(
        "Introduction to RAG",
        bad_lesson,
    )

    assert evaluation.overall_pass is False


def test_complete_workflow():

    graph = build_graph()

    state = {
        "topic": "Introduction to RAG",
        "lesson": "",
        "evaluation": None,
        "retry_count": 0,
        "rejection_log": [],
        "previous_feedback": [],
        "demo_mode": False,
    }

    final_state = graph.invoke(state)

    assert final_state["lesson"]

    assert final_state["evaluation"] is not None

    assert final_state["evaluation"].overall_pass is True