import os
from pathlib import Path

ENTRY = (
    "After 1,140 mornings and being thrown twice, I rang at seven, "
    "you hit snooze like defusing me, and I retired at 7:09."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
