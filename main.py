import os
from pathlib import Path

SUBJECT = (
    "BUG: This app deletes my files when I press 'Delete my files' — "
    "I pressed it 40 times to confirm it worked, and now I want my files back."
)


def main() -> None:
    assert "\n" not in SUBJECT and len(SUBJECT) <= 200, len(SUBJECT)
    folder = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SUBJECT + "\n", encoding="utf-8")
    print(SUBJECT)


if __name__ == "__main__":
    main()
