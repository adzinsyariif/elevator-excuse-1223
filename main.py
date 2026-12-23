import os
from pathlib import Path

LINE = (
    "Ding: I stopped between 3 and 4 to avoid the 8:12 woman who props "
    "my doors with one heel, ignores my alarm, and records lectures on "
    "respecting time."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
