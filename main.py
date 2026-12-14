import os
from pathlib import Path

ENTRY = (
    "My assistant booked the wrong restaurant, then apologized in three "
    "paragraphs with bullet points, so I ate there to make it stop."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
