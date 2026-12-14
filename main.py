import os
from pathlib import Path

ENTRY = (
    "Someday Is Today Day: send the drafted text, eat the good "
    "leftovers, and finally use the fancy soap."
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
