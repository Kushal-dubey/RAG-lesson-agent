from app.agents.evaluator import evaluate_lesson
from app.agents.generator import regenerate_lesson


topic = "Introduction to RAG"


# --------------------------------------------------
# DELIBERATELY BAD LESSON
# --------------------------------------------------

bad_lesson = """
# Introduction to RAG

RAG means Retrieval-Augmented Generation.

RAG is a type of encryption that guarantees that
AI answers are always correct.

Embeddings are encrypted versions of text.

RAG works by searching information and then
giving that information to an AI model.

Vector databases are databases that store passwords.

This is everything a beginner needs to know.
"""


print("\n" + "=" * 60)
print("BAD LESSON")
print("=" * 60)

print(bad_lesson)


# --------------------------------------------------
# EVALUATE THE BAD LESSON
# --------------------------------------------------

print("\n" + "=" * 60)
print("EVALUATING BAD LESSON")
print("=" * 60)

evaluation = evaluate_lesson(
    topic,
    bad_lesson
)


print("\nAccuracy:", evaluation.accuracy)
print("Beginner Friendly:", evaluation.beginner_friendly)
print("Example:", evaluation.example)
print("Jargon Explained:", evaluation.jargon_explained)
print("Key Concepts:", evaluation.key_concepts)
print("Teaching Flow:", evaluation.teaching_flow)

print("\nOverall Pass:", evaluation.overall_pass)

print("\nFeedback:")

for item in evaluation.feedback:
    print("-", item)


# --------------------------------------------------
# REGENERATE IF FAILED
# --------------------------------------------------

if not evaluation.overall_pass:

    print("\n" + "=" * 60)
    print("REGENERATION STARTED")
    print("=" * 60)

    improved_lesson = regenerate_lesson(
        topic,
        bad_lesson,
        evaluation.feedback
    )

    print("\n" + "=" * 60)
    print("IMPROVED LESSON")
    print("=" * 60)

    print(improved_lesson)

else:

    print("\nSomething is wrong.")
    print("The deliberately bad lesson passed.")