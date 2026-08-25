from typing import TypedDict


class LessonState(TypedDict):
    topic: str
    lesson: str
    evaluation: object
    retry_count: int
    rejection_log: list
    previous_feedback: list[str]
    demo_mode: bool