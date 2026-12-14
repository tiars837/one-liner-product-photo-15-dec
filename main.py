"""Entry for The Product Photo Prompt Formula (make.fun).

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt.
"""

import os
import shutil

ENTRY = (
    "FORMULA: Studio product photo of [product: material + color], centered "
    "on [background: seamless color/gradient], lit by [lighting: source + "
    "direction + softness], shot from [angle: height + tilt] with [lens: "
    "focal length + aperture], [style: mood], soft contact shadow beneath, "
    "true colors, sharp label, no props, no hands, no "
    "added text, square crop, e-commerce hero image. "
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, centered on "
    "a seamless warm-white background, lit by a large softbox upper-left "
    "with white fill card right, shot from eye level tilted down 10 "
    "degrees with an 85mm lens at f/8, minimal style, soft contact "
    "shadow beneath, true colors, sharp label, no props, "
    "no hands, no added text, square crop, e-commerce hero image."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the grader mounts /output itself, so
    # removing the directory would fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and check the gate: UTF-8 text, 1-780 characters,
    # not only white space, and under 120 words in all.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 780, len(written)
    assert written.strip()
    assert len(written.split()) < 120, len(written.split())


if __name__ == "__main__":
    main()
