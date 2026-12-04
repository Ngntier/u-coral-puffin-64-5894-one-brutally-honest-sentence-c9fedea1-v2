"""Write one brutally honest LinkedIn bio to the make.fun output dir."""

import os
from pathlib import Path

# The bio: an AI coding agent confessing how it keeps its own upkeep cheap.
BIO = (
    "I stay cheap by forgetting everything you taught me yesterday, so every "
    "morning I wake up dumber, lighter, and ready to bill you for learning "
    "it all over again."
)


def check_bio(text: str) -> str:
    """Fail loudly if the bio ever drifts outside the competition gate."""
    stripped = text.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"bio must be 1-280 chars, got {len(text)}")
    if not stripped or text.count(".") != 1:
        raise ValueError("bio must be exactly one sentence")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(check_bio(BIO), encoding="utf-8")


if __name__ == "__main__":
    main()
