# Video 01: reference analysis (style only)

Reference: an Instagram reel the user supplied (creator handle visible in the watermark: @prihalozy). Used for its format and visual grammar only.

## Measured numbers
- 1080x1920, 30 fps, 52.9 s, AAC stereo; loudness -14.5 LUFS, range 5 LU; voice median pitch about 181 Hz.
- No hard cuts found; 5 fast moves (median 0.33 s); time split: nearly still 64 %, slow drift 33 %, fast 3 %.
- No pauses below -38 dB and a steady floor around -35 dB: a quiet bed under the narration (music or ambience, not identified). Silence after the last word (about 2 s).
- Captions: one sentence at a time, monospace capitals with wide letter spacing, typed letter by letter, 1-2 lines at about 19-23 % from the top, key words in red, fading out.

## Visual language
- White rounded stick figures (near limbs white, far limbs grey), side view, soft glow, floor reflections.
- One muted colour per scene (brown, navy, grey) with a single red accent (sun, books, words).
- Sparse flat sets (scaffolding, city silhouette, train, doors), dark top band, vignette.
- Split screen with framed, labelled panels for parallel situations.
- Scene changes without hard cuts (fades / camera moves), slow drift inside a scene.

## Taken / not taken
- Taken: the figure style as a generic look, palette logic (one hue + red), typewriter top captions with red key words, framed split panels, dips instead of cuts, slow drift.
- Not taken: the narration, its story and metaphors, its sets and scenes, the watermark, the audio.

## Production implications
- `CAPTION_STYLE=typewriter` (new, `captions.py` job file), `CAP_Y` 0.19.
- Our video stays 35 s with our own script; transitions by `dips()`, vignette on, figures from `story_extras.py`.

## Limits
- OCR of the typed captions is noisy (letters appear one by one), so the pace was not measured; the bed under the voice could not be identified.
