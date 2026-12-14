"""The Product Photo Prompt Formula — make.fun entry.

Writes a reusable AI product-photo prompt formula (under 120 words)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

MAX_WORDS = 120

TEXT = (
    "FORMULA: [product, material, color] on [background], [lighting], "
    "[angle], [lens], [style], [one prop], photorealistic, sharp focus, "
    "no text/hands.\n"
    "Slots — Lighting: soft window/golden-hour/studio softbox; Background: "
    "linen/marble/pastel seamless; Angle: 45° three-quarter/flat-lay/"
    "eye-level; Lens: 85mm f/2.8 (detail) or 35mm f/5.6 (scene); Style: "
    "minimal/editorial/rustic; Crop: 4:5 listing, 1:1 thumbnail.\n"
    "Example: Matte sage ceramic mug with speckled glaze on rumpled cream "
    "linen, soft window light from left, 45° three-quarter view, 85mm "
    "f/2.8, minimal Scandinavian editorial, one eucalyptus sprig, gentle "
    "steam, 4:5 crop, photorealistic, no text/hands."
)


def validate(text):
    """Formula must name every slot, give an example, stay under the cap."""
    assert text == text.strip(), "entry must not have padding"
    assert 1 <= len(text.split()) <= MAX_WORDS, "entry must be <=120 words"
    for slot in ("[background]", "[lighting]", "[angle]", "[lens]", "[style]"):
        assert slot in text, f"missing template slot {slot}"
    assert "Example:" in text and "ceramic mug" in text, "needs filled example"
    return text


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the formula"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(TEXT))


if __name__ == "__main__":
    main()
