![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)
![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/inikangai14-sys/ai-video-formula/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/inikangai14-sys/ai-video-formula/reward.svg)

# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula for AI animation video that locks one character, one sound, and one look across every scene — applied scene by scene to *Milo the Orange Cat and the Rain Lantern*.

## How it works

`main.py` (Python 3.13, stdlib only) writes the formula text to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), with a built-in self-check that
the text is 1–1000 characters.

```sh
python3 main.py
```

## The formula (996 chars)

- **Template:** `"[Milo sheet] + seed 42 + ref image + [action] + [camera] | 9:16, 24fps, Pixar-style 3D, soft warm light | [sound cue]"`
- **Character lock:** Midjourney sheet (front/side/back) of Milo — small orange tabby, big green eyes, blue knitted scarf; seed 42 fixed; same ref image in every Pika prompt.
- **Sound lock:** Milo = ElevenLabs voice "Milo-warm", one voice only; each friend one fixed voice; 3-layer mix (rain ambience + SFX + score); Suno piano, 70 BPM, one motif.
- **Quality lock:** 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow-mo, 5s clips.
- **Workflow:** sheet → seed+ref → generate scenes 1–3 → match frames → mix in CapCut → export. Last frame of scene N is the first ref of scene N+1.

See [VARIANTS.md](VARIANTS.md) for the 5 candidate texts and why V5 was chosen.

## License

MIT
