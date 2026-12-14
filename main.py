import os
from pathlib import Path

ENTRY = (
    "Sorry, my train sat between stations for 20 minutes; the "
    "conductor's only update was a sigh, then a longer sigh."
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
