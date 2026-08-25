from app.agents.generator import generate_lesson
from app.agents.evaluator import evaluate_lesson


topic = "Introduction to RAG"

print("\nGenerating lesson...")
lesson = generate_lesson(topic)

print("\n" + "=" * 60)
print("LESSON")
print("=" * 60)
print(lesson)

print("\nEvaluating lesson...")

evaluation = evaluate_lesson(topic, lesson)

print("\n" + "=" * 60)
print("EVALUATION")
print("=" * 60)

print("Accuracy:", evaluation.accuracy)
print("Beginner Friendly:", evaluation.beginner_friendly)
print("Example:", evaluation.example)
print("Jargon Explained:", evaluation.jargon_explained)
print("Key Concepts:", evaluation.key_concepts)
print("Teaching Flow:", evaluation.teaching_flow)

print("\nOverall Pass:", evaluation.overall_pass)

print("\nFeedback:")

for item in evaluation.feedback:
    print("-", item)