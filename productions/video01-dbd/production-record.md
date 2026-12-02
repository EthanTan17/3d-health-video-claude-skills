# Video 01 production record: "Tagihan 28 juta karena DBD" (Indonesian)

## Result (v3, current: flat look closer to the reference)
- Final: https://d2ol7oe51mr4n9.cloudfront.net/user_3MvLR89Uc1N9UA9ptfocmThd1Mi/ed5ae040-2595-4f8e-85f3-cca7f8124187.mp4 (md5 8f82f3dc5635e14f58b4dd0155a807c9, 11.4 MB)
- Clean master (no captions, no sound): https://d2ol7oe51mr4n9.cloudfront.net/user_3MvLR89Uc1N9UA9ptfocmThd1Mi/61ff7307-8fa3-448b-82e7-fbc65244083d.mp4 (md5 5083068205787f1ca50c695b3eaa6517)
- 1080x1920, 30 fps, 1056 frames, 35.2 s, -14.3 LUFS, peak -4.1 dBFS. dbd_v3.py + story_extras.py flat_look (no lamps, diffuse-only ambient, inverted-hull outlines, 80 mm lens, black top letterbox 18%, caption CAP_Y 0.095, glossy floor, vignette, dips to black). Same voice and words.json as v2.
- Why v3: user found v2 "beda jauh dari video contoh".

## Result (v2, superseded)
- Final: https://d2ol7oe51mr4n9.cloudfront.net/user_3MvLR89Uc1N9UA9ptfocmThd1Mi/2f55782c-6853-4f9b-b665-93ca4552754d.mp4 (md5 01f7aa367ea8915b02adaa090169b0e4, 14.5 MB)
- Clean master (no captions, no sound): https://d2ol7oe51mr4n9.cloudfront.net/user_3MvLR89Uc1N9UA9ptfocmThd1Mi/81a1d012-00b4-48ac-8a45-79722204405f.mp4 (md5 2170ef2927e1ec25a0d2c74dead6999a)
- 1080x1920, 30 fps, 1056 frames, 35.2 s, -14.3 LUFS, peak -4.1 dBFS. Typewriter captions (CAPTION_STYLE=typewriter), flat stickman look (dbd_v2.py + story_extras.py).

## Voice
- ElevenLabs connector (user's own account): voice "Briand Roy - Warm Indonesian Narrator" (Is6KfMvNB9qAHfDCftPx), model eleven_v4, prompt tag "[reflective, steady pace]", one take, 578 credits of the free 10,000 per month.
- Raw 35.36 s -> vo_prep.py target 31.6: tempo 1.09, 31.56 s. asr.py + align.py; S01 number words patched from the ElevenLabs raw timings (patch_words.py).
- Heard differently: "dengue" ~ "dengui", "anjlok" ~ "anjlog", "pembuluh" ~ "pembulu", "andai" ~ "anda". Listen before publishing.

## Render
- Higgsfield credits were 0, so no GPU. Rendered free on the Higgsfield XL sandbox (4 CPU): 540x960, 16 samples, on twos (odd frames, 528), about 7-12 s per frame, 8 chunks of 15 minutes. Upscaled with Lanczos to 1080x1920, captions burned at full size afterwards (post.sh).
- Sync: word start, final vs voice: median 0.000 s, p95 0.028 s.

## Lessons
- Flat look: hide lamps, mix world by Light Path "Is Diffuse Ray" so camera rays see black; outline mix factor = Backfacing (black emission on input 1). With a long lens, re-parent HUD children to a rig scaled 36/lens and call flat_look() after all HUD objects exist.
- letterbox(): set location.z only, never x/y, or the box drifts across the frame.
- level_box() is built around x = 0: move it to the set (lvl.location.x = X) or the water body is empty.
- hud_label(t1 = next cue - 0.05) leaves the label on screen into the next shot because vanish lasts 0.2 s: end labels 0.25 s before a cut.
- Free CPU path is viable for flat looks: about 1.5 hours for 35 s at 540x960 on twos.
