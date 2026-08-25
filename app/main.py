from app.graph import build_graph

from app.utils.output import (
    save_final_lesson,
    save_rejection_log,
)


def main():

    topic = "Introduction to RAG"

    graph = build_graph()

    initial_state = {
        "topic": topic,
        "lesson": "",
        "evaluation": None,
        "retry_count": 0,
        "rejection_log": [],
        "previous_feedback": [],
        "demo_mode": False,
    }

    print("\n" + "=" * 70)
    print("RAG SELF-EVALUATING LESSON AGENT")
    print("=" * 70)

    print("\nTopic:", topic)
    print("\nGenerating and evaluating lesson...")

    final_state = graph.invoke(initial_state)

    evaluation = final_state["evaluation"]

    print("\n" + "=" * 70)
    print("FINAL EVALUATION")
    print("=" * 70)

    print("Overall Pass:", evaluation.overall_pass)

    print("\nRetry Count:", final_state["retry_count"])

    # Save rejection history
    save_rejection_log(
        final_state["rejection_log"]
    )

    # Save lesson only if it passed
    if evaluation.overall_pass:

        save_final_lesson(
            final_state["lesson"]
        )

        print("\n" + "=" * 70)
        print("FINAL LESSON")
        print("=" * 70)

        print(final_state["lesson"])

        print("\n" + "=" * 70)
        print("OUTPUT FILES")
        print("=" * 70)

        print("Final lesson:")
        print("outputs/final_lesson.md")

        print("\nRejection log:")
        print("outputs/rejection_log.json")

    else:

        print("\n" + "=" * 70)
        print("QUALITY GATE FAILED")
        print("=" * 70)

        print(
            "No final lesson was saved because "
            "the lesson did not pass evaluation."
        )

        print("\nRejection log:")
        print("outputs/rejection_log.json")


if __name__ == "__main__":
    main()