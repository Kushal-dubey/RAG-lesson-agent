from app.utils.llm import llm
from app.prompts.generator_prompt import (
    GENERATOR_PROMPT,
    REGENERATION_PROMPT,
)


def generate_lesson(
    topic: str,
    previous_feedback: list[str] | None = None,
) -> str:

    if previous_feedback is None:
        previous_feedback = []

    if previous_feedback:
        memory_text = "\n".join(
            f"- {item}" for item in previous_feedback
        )
    else:
        memory_text = "No previous feedback is available."

    prompt = GENERATOR_PROMPT.format(
        topic=topic,
        previous_feedback=memory_text,
    )

    response = llm.invoke(prompt)

    return response.content


def regenerate_lesson(
    topic: str,
    lesson: str,
    feedback: list[str],
) -> str:

    feedback_text = "\n".join(
        f"- {item}" for item in feedback
    )

    prompt = REGENERATION_PROMPT.format(
        topic=topic,
        lesson=lesson,
        feedback=feedback_text,
    )

    response = llm.invoke(prompt)

    return response.content