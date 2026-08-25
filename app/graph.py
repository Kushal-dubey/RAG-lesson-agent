from langgraph.graph import StateGraph, START, END

from app.state import LessonState
from app.agents.generator import (
    generate_lesson,
    regenerate_lesson,
)
from app.agents.evaluator import evaluate_lesson

from app.agents.memory import (
    init_memory,
    save_rejection,
    get_previous_feedback,
)


MAX_RETRIES = 2


def generate_node(state: LessonState):

    previous_feedback = get_previous_feedback(
        state["topic"]
    )

    if state["demo_mode"]:

        lesson = """
# Introduction to RAG

## What is it?

RAG means Retrieval-Augmented Generation.
RAG is a type of encryption that guarantees
that AI answers are always correct.

## Why is it important?

RAG is useful because it makes every AI answer
100% accurate.

## How does it work?

RAG encrypts documents and stores them in a
database. The AI then decrypts the information.

## Simple Example

There is no simple example in this lesson.

## Important Terms

Embeddings are encrypted versions of text.

## Recap

RAG guarantees that AI systems cannot make mistakes.
"""

    else:

        lesson = generate_lesson(
            state["topic"],
            previous_feedback,
        )

    return {
        "lesson": lesson,
        "previous_feedback": previous_feedback,
        "retry_count": 0,
        "rejection_log": [],
    }


def evaluate_node(state: LessonState):
    evaluation = evaluate_lesson(
        state["topic"],
        state["lesson"],
    )

    return {
        "evaluation": evaluation,
    }


def regenerate_node(state: LessonState):
    evaluation = state["evaluation"]

    feedback = evaluation.feedback
    
    attempt = state["retry_count"] + 1
    
    save_rejection(
        topic=state["topic"],
        attempt=attempt,
        feedback=feedback,
    )


    improved_lesson = regenerate_lesson(
        state["topic"],
        state["lesson"],
        feedback,
    )

    rejection_entry = {
        "attempt": state["retry_count"] + 1,
        "result": "FAIL",
        "feedback": feedback,
        "lesson_before_regeneration": state["lesson"],
    }

    return {
        "lesson": improved_lesson,
        "retry_count": state["retry_count"] + 1,
        "rejection_log": (
            state["rejection_log"] + [rejection_entry]
        ),
    }


def decide_next_step(state: LessonState):
    evaluation = state["evaluation"]

    if evaluation.overall_pass:
        return "finish"

    if state["retry_count"] >= MAX_RETRIES:
        return "finish"

    return "regenerate"


def build_graph():
    graph = StateGraph(LessonState)

    graph.add_node("generate", generate_node)
    graph.add_node("evaluate", evaluate_node)
    graph.add_node("regenerate", regenerate_node)

    graph.add_edge(START, "generate")

    graph.add_edge("generate", "evaluate")

    graph.add_conditional_edges(
        "evaluate",
        decide_next_step,
        {
            "finish": END,
            "regenerate": "regenerate",
        },
    )

    graph.add_edge("regenerate", "evaluate")

    return graph.compile()