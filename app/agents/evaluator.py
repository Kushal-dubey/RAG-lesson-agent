from pydantic import BaseModel, Field
from app.utils.llm import llm
from app.prompts.evaluator_prompt import EVALUATOR_PROMPT


class EvaluationResult(BaseModel):
    accuracy: bool = Field(description="Whether the lesson is technically accurate")
    beginner_friendly: bool = Field(description="Whether the lesson is understandable to a beginner")
    example: bool = Field(description="Whether the lesson contains a useful simple example")
    jargon_explained: bool = Field(description="Whether important technical terms are explained")
    key_concepts: bool = Field(description="Whether the key concepts are covered")
    teaching_flow: bool = Field(description="Whether the lesson has a logical teaching flow")
    overall_pass: bool = Field(description="True only when all six checks pass")
    feedback: list[str] = Field(description="Specific problems that should be fixed")


structured_llm = llm.with_structured_output(EvaluationResult)


def evaluate_lesson(topic: str, lesson: str) -> EvaluationResult:
    prompt = EVALUATOR_PROMPT.format(
        topic=topic,
        lesson=lesson
    )

    result = structured_llm.invoke(prompt)
    
    result.overall_pass = all([
    result.accuracy,
    result.beginner_friendly,
    result.example,
    result.jargon_explained,
    result.key_concepts,
    result.teaching_flow,
])

    return result