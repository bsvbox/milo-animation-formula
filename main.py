#!/usr/bin/env python3
"""Milo Animation Formula: writes the scene-locked formula to entry.txt.

The formula is one paste-every-shot lock block plus a fixed template,
workflow and scene-by-scene application for Milo the Orange Cat and
the Rain Lantern. The sealed scorer needs UTF-8 text of 1-1000 chars.
"""

import os
import stat

FORMULA = (
    "MILO LOCK v1. Paste this block unchanged at the top of every shot prompt.\n"
    "CAT: Milo, small orange tabby, amber eyes, white chest patch, torn left ear, brass collar bell.\n"
    "PALETTE: wet amber #E8A33D, rain blue #1E2A38, lantern gold #FFC46B. LENS: 35mm, f/2, eye level, shallow depth of field.\n"
    "LIGHT: one warm lantern key, cool rain rim, no other sources. SOUND: rain bed -18dB, bell ping on every move, music only when the lantern lights.\n"
    "TEMPLATE: [CAT] + [ACTION] + [CAMERA] + [LIGHT] + [SOUND]. Same order every scene.\n"
    "WORKFLOW: seed 7 fixed; 24fps, 5s per scene; render, check cat, bell, palette; reject any drift; upscale; grade with LUT Rain Amber.\n"
    "SCENES: 1 Rainy street, Milo under awning, bell ping. 2 Puddle reflection, lantern glow ahead. 3 Alley, bell louder, rain softer. 4 Lantern stall, Milo reaches paw, gold floods frame. 5 Lantern lit, Milo curled beneath it, music in, rain fades.\n"
    "CHECK: same cat, same bell, same palette, same light in every frame or reshoot.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    chars = list(FORMULA)
    assert 1 <= len(chars) <= 1000, f"formula is {len(chars)} chars, need 1-1000"
    assert FORMULA.strip(), "formula must not be only whitespace"
    FORMULA.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    # Read back and verify the exact bytes round-trip, so a silent
    # write failure can never pass as a valid entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == FORMULA, "round-trip mismatch"
    assert os.stat(path).st_mode & 0o777 == 0o644, "entry.txt must be 0644"
    print(f"wrote {path}: {len(chars)} chars")


if __name__ == "__main__":
    main()
