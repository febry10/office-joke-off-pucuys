"""Office Joke-Off entry: write one original one-sentence office joke.

The joke is a single sentence about sprint retrospectives, where the
team's fix for a meeting that ran too long is to schedule an even longer
meeting about it. Deterministic output: the exact same joke every run.

Why this premise: retrospectives are supposed to fix process pain, so
answering "meetings are too long" with "more meeting" is the surprising
turn -- the process eats its own tail, in one office-true sentence.
"""

import os

JOKE = (
    "Our sprint retrospective concluded the sprint was too long, "
    "so we scheduled a longer meeting to discuss shortening it."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Create the file with mode 0644 directly via the open() mode argument.
    os.umask(0o022)
    fd = os.open(entry_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
