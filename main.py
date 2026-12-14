import os
from pathlib import Path

ENTRY = (
    "3%. You used me as a flashlight to find my charger, filmed the cat, "
    "then asked for directions home. I know the way. Keeping it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(ENTRY), len(ENTRY.split()), ENTRY)


if __name__ == "__main__":
    main()
