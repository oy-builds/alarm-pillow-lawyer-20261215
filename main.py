"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

from pathlib import Path

LINE = "It's 5 a.m., your pillow has hired a lawyer, and I've been subpoenaed as the loud witness."


def main() -> None:
    if not (1 <= len(LINE) <= 140) or not LINE.endswith("."):
        raise ValueError("entry line must be 1-140 characters and end with a period")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
