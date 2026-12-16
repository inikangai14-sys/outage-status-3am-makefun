import os
from pathlib import Path

ENTRY = (
    "3:07 a.m.: production is down, we're rolling back the deploy, "
    "and this status page is now our most reliable product."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
