import json
from pathlib import Path


OUTPUT_DIR = Path("outputs")


def save_final_lesson(lesson: str):
    OUTPUT_DIR.mkdir(exist_ok=True)

    file_path = OUTPUT_DIR / "final_lesson.md"

    file_path.write_text(
        lesson,
        encoding="utf-8",
    )

    return file_path


def save_rejection_log(rejection_log: list):
    OUTPUT_DIR.mkdir(exist_ok=True)

    file_path = OUTPUT_DIR / "rejection_log.json"

    file_path.write_text(
        json.dumps(
            rejection_log,
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    return file_path