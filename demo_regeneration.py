from app.graph import build_graph
from app.utils.output import save_rejection_log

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
        "demo_mode": True,
    }

    print("\n" + "=" * 70)
    print("DELIBERATE ERROR DEMO")
    print("=" * 70)

    print("\nThe workflow will start with an intentionally incorrect lesson.")

    final_state = graph.invoke(initial_state)
    save_rejection_log(
    final_state["rejection_log"]
)

    print("\n" + "=" * 70)
    print("FINAL LESSON AFTER REGENERATION")
    print("=" * 70)

    print(final_state["lesson"])

    print("\n" + "=" * 70)
    print("FINAL EVALUATION")
    print("=" * 70)

    evaluation = final_state["evaluation"]

    print("Overall Pass:", evaluation.overall_pass)

    print("\nEvaluation Feedback:")

    for item in evaluation.feedback:
        print("-", item)

    print("\n" + "=" * 70)
    print("REJECTION LOG")
    print("=" * 70)

    if not final_state["rejection_log"]:
        print("No rejection recorded.")

    else:

        for entry in final_state["rejection_log"]:

            print("\nAttempt:", entry["attempt"])
            print("Result:", entry["result"])

            print("Problems detected:")

            for item in entry["feedback"]:
                print("-", item)


if __name__ == "__main__":
    main()