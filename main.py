import os
from pathlib import Path

ENTRY = (
    "FORMULA: [aspect] studio photo of [product: material+color], "
    "filling 80% of frame, centered on [background], [lighting], "
    "shot at [angle] with [lens], [style], true color, sharp detail, "
    "soft shadow, no hands, no added text, no props. "
    "EXAMPLE: Square studio photo of a matte sage ceramic mug, filling "
    "80% of frame, centered on seamless warm-white, diffused window "
    "light from left, shot at 45 degrees with 85mm lens, minimal "
    "editorial style, true color, sharp glaze, soft shadow, no hands, "
    "no added text, no props."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(ENTRY), len(ENTRY.split()), ENTRY)


if __name__ == "__main__":
    main()
