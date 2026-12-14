import os
from pathlib import Path

ENTRY = (
    "In my dream I worked a full night shift, so waking at seven felt "
    "like clocking in twice. I declined."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
