import os
from pathlib import Path

# Mug voice: a 3 PM text, thirsty and dramatic — the owner refilled
# a water bottle twice while promising "in a minute" since lunch, and
# the closing punchline treats the mug like a rescheduled meeting.
LINE = (
    "3 PM. Still empty. You've refilled your water bottle twice and "
    "called me 'in a minute' since lunch — I'm a mug, not a meeting "
    "you can reschedule."
)


def output_path() -> Path:
    """Resolve the entry file location from the environment."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
