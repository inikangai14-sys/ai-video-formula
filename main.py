"""Best AI Video Formula for Animation - Milo the Orange Cat and the Rain Lantern.

Writes one compact, repeatable AI animation formula (<=1000 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Stdlib only: os, sys.
"""

import os
import sys

TEXT = """MILO FORMULA - LOCK-THEN-SHOOT.
TEMPLATE: "[Milo sheet] + seed 42 + ref image + [action] + [camera] | 9:16, 24fps, Pixar-style 3D, soft warm light | [sound cue]"
CHARACTER: Midjourney sheet, front/side/back - Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42 fixed; same ref image in every Pika prompt.
SOUND: Milo = ElevenLabs "Milo-warm", one voice only; each friend one fixed voice. 3-layer mix: rain ambience + SFX (meow, steps) + score. Music: Suno piano, 70 BPM, one motif.
QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow-mo, 5s clips.
WORKFLOW: sheet > seed+ref > gen S1-S3 > match frames > mix in CapCut > export.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in, rain SFX.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up, piano swells.
S3: Milo shares light with friends under one big umbrella, wide static, warm meow.
CARRY: last frame of scene N = first ref of scene N+1; check sheet, seed, voice each scene."""


def main():
    if not (1 <= len(TEXT) <= 1000) or not TEXT.strip():
        print(f"entry text length {len(TEXT)} out of gate 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
