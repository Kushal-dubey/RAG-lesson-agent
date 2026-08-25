from app.agents.memory import (
    init_memory,
    save_rejection,
    get_previous_feedback,
)


init_memory()

save_rejection(
    topic="Introduction to RAG",
    attempt=1,
    feedback=[
        "The term embeddings was not explained.",
        "The example was too technical.",
    ],
)

previous_feedback = get_previous_feedback(
    "Introduction to RAG"
)

print("\nPrevious feedback:")

for feedback in previous_feedback:
    print("\n---")
    print(feedback)