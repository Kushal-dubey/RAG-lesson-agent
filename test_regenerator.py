from app.agents.generator import (
    generate_lesson,
    regenerate_lesson,
)
from app.agents.evaluator import evaluate_lesson


topic = "Introduction to RAG"


print("\n" + "=" * 60)
print("STEP 1: GENERATING LESSON")
print("=" * 60)

lesson = generate_lesson(topic)

print(lesson)


print("\n" + "=" * 60)
print("STEP 2: EVALUATING LESSON")
print("=" * 60)

evaluation = evaluate_lesson(topic, lesson)

print("Overall Pass:", evaluation.overall_pass)

print("\nFeedback:")

for item in evaluation.feedback:
    print("-", item)


if not evaluation.overall_pass:

    print("\n" + "=" * 60)
    print("STEP 3: REGENERATING LESSON")
    print("=" * 60)

    improved_lesson = regenerate_lesson(
        topic,
        lesson,
        evaluation.feedback,
    )

    print(improved_lesson)

else:

    print("\nLesson already passed. No regeneration needed.")