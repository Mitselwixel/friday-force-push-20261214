import os
from pathlib import Path

LINE = (
    "Sorry, I force-pushed main on Friday — I asked myself for a second "
    "opinion, we reached consensus 2–0, and your commits were outvoted."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
