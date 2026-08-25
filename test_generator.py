from app.agents.generator import generate_lesson


topic = "Introduction to RAG"

lesson = generate_lesson(topic)

print("\n" + "=" * 60)
print("GENERATED LESSON")
print("=" * 60)

print(lesson)

print("=" * 60)