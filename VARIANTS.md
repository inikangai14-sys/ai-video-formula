# Candidate variants — Best AI Video Formula for Animation

Gate: 1–1000 chars, UTF-8, non-whitespace. All counts verified with `len(text)`.

## V1 — 1095 chars — REJECTED (over gate)

```
FORMULA: LOCK-THEN-SHOOT for AI animation.
TEMPLATE: "[Milo sheet] + seed 42 + ref image | [action] | [camera] | 9:16 24fps Pixar-style 3D soft warm light | [sound cue]"
CHARACTER: Milo = small orange tabby, big green eyes, blue knitted scarf. Sheet: front/side/back via Midjourney. Seed 42 fixed. Same ref image in every Pika prompt.
SOUND: Milo voice = ElevenLabs clone "Milo-warm", one voice, never swapped; friends one fixed voice each. Design: 3-layer mix - rain ambience + SFX (meow, steps) + score. Music: solo piano, 70 BPM, one motif, all scenes.
QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow motion, 5s Pika clips.
WORKFLOW: 1 sheet 2 seed+ref 3 gen S1-3 4 match last frame to next first frame 5 mix in CapCut 6 export.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in, rain SFX.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up, piano swells.
S3: Milo shares light with friends under one big umbrella, wide static, warm meow.
CARRY: last frame of scene N is the first ref of scene N+1; re-check sheet, seed, voice every scene.
```

## V2 — 861 chars — runner-up (shortest, but weaker sound block)

```
MILO FORMULA - repeatable AI animation in 6 steps: 1 Midjourney character sheet (front/side/back): small orange tabby, big green eyes, blue knitted scarf. 2 Lock seed 42 + same ref image in every Pika prompt. 3 Prompt template: "[sheet] + seed 42 + [action] + [camera] | 9:16, 24fps, Pixar-style 3D, soft warm light | [sound cue]". 4 Generate 5s clips, camera locked, slow motion. 5 Sound: ElevenLabs voice "Milo-warm" for Milo only, one fixed voice per friend; 3-layer mix (rain ambience + meow/steps SFX + solo piano 70 BPM, one motif). 6 Mix in CapCut, export 1080x1920.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up.
S3: Milo shares light with friends under one big umbrella, wide static.
CARRY: last frame of scene N = first ref of scene N+1; check sheet, seed, voice each scene.
```

Shortest (tie-break advantage) and complete, but the music tool is unnamed
(no Suno) and the per-scene prompts carry no sound cue each.

## V3 — 1020 chars — REJECTED (over gate)

```
AI VIDEO FORMULA - Milo the Orange Cat and the Rain Lantern.
TEMPLATE: [Milo sheet + seed 42 + ref image] + [action] + [camera] + [sound cue] | 9:16, 24fps, Pixar-style 3D, soft warm light.
CHARACTER LOCK: Milo = small orange tabby, big green eyes, blue knitted scarf. Midjourney sheet (front/side/back); seed 42 fixed; same ref image every scene.
SOUND LOCK: Milo = ElevenLabs voice "Milo-warm" only; each friend one fixed voice. 3-layer design: rain ambience + SFX (meow, footsteps) + score. Music: solo piano, 70 BPM, one motif all scenes.
QUALITY LOCK: 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow motion, 5s Pika clips.
WORKFLOW: sheet > seed+ref > gen S1-3 > match frames > mix in CapCut > export.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up.
S3: Milo shares light with friends under one big umbrella, wide static.
CARRY: last frame of scene N = first ref of scene N+1; re-check sheet, seed, voice each scene.
```

## V4 — 992 chars — runner-up (numbered workflow, weaker sound block)

```
LOCK-THEN-SHOOT: a repeatable AI animation formula.
1 SHEET: Midjourney front/side/back - Milo, small orange tabby, big green eyes, blue knitted scarf.
2 TEMPLATE: "[sheet] + seed 42 + ref image + [action] + [camera] | 9:16, 24fps, Pixar-style 3D, soft warm light | [sound cue]".
3 TOOLS: Midjourney (sheet) + Pika 2.2 (5s clips) + ElevenLabs (voices) + Suno (piano) + CapCut (mix).
4 CHARACTER: seed 42 fixed, same ref image in every scene.
5 SOUND: Milo = ElevenLabs "Milo-warm", one voice; each friend one fixed voice. 3-layer mix: rain + meow/steps SFX + piano 70 BPM, one motif.
6 QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow-mo.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in, rain SFX.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up, piano swells.
S3: Milo shares light with friends under one big umbrella, wide static, warm meow.
CARRY: last frame of scene N = first ref of scene N+1; check sheet, seed, voice each scene.
```

Strong numbered step order, but Suno is only in the tools line (not inside the
sound block) and "one voice" lacks the "only" that stresses the lock.

## V5 — 996 chars — CHOSEN (final, in main.py)

```
MILO FORMULA - LOCK-THEN-SHOOT.
TEMPLATE: "[Milo sheet] + seed 42 + ref image + [action] + [camera] | 9:16, 24fps, Pixar-style 3D, soft warm light | [sound cue]"
CHARACTER: Midjourney sheet, front/side/back - Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42 fixed; same ref image in every Pika prompt.
SOUND: Milo = ElevenLabs "Milo-warm", one voice only; each friend one fixed voice. 3-layer mix: rain ambience + SFX (meow, steps) + score. Music: Suno piano, 70 BPM, one motif.
QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, camera locked, slow-mo, 5s clips.
WORKFLOW: sheet > seed+ref > gen S1-S3 > match frames > mix in CapCut > export.
S1: Milo walks alone in drizzle, lantern unlit, slow push-in, rain SFX.
S2: lantern glows warm gold, rain turns to sparkles, tilt-up, piano swells.
S3: Milo shares light with friends under one big umbrella, wide static, warm meow.
CARRY: last frame of scene N = first ref of scene N+1; check sheet, seed, voice each scene.
```

## Why V5 wins (per judge criterion, in order)

1. **Full formula** — template + numbered workflow + named tool chain
   (Midjourney, Pika, ElevenLabs, Suno, CapCut) + settings + 3 per-scene
   prompts. Every variant has this; V5 keeps it all.
2. **Character lock** — labeled CHARACTER block: sheet (front/side/back),
   seed 42 fixed, same ref image in every Pika prompt. Clearest of the five.
3. **Sound lock** — labeled SOUND block: one voice only (ElevenLabs
   "Milo-warm"), one fixed voice per friend, named 3-layer mix, music plan
   (Suno piano, 70 BPM, one motif). V5 is the only variant naming the music
   tool inside the sound block.
4. **Quality lock** — labeled QUALITY block: 1080x1920, 24fps, Pixar-style 3D,
   soft warm light, camera locked, slow-mo, 5s clips.
5. **Clear and repeatable** — WORKFLOW line gives step order; every scene
   prompt carries its own sound cue (rain SFX / piano swells / warm meow);
   CARRY line states the frame-matching handover between scenes.

V2 is 135 chars shorter (tie-break edge) but loses the named music tool and
per-scene sound cues; V4 is 4 chars shorter but buries Suno in the tools line.
V5 trades 4–135 chars for the clearest criterion-3 block, which decides
before the tie-break ever applies.
