---
name: 3d-disease-video
description: Makes a short vertical 3D video (Blender code, AI narration, word-by-word captions) that explains the cause and effect of a disease, how it worsens and how it can kill, ending with warning signs and prevention, from a topic, a script, or a reference video. Use for "video penyakit 3D", "sebab akibat penyakit", "bagaimana penyakit X bisa mematikan", disease explainer shorts, Reels, TikTok or Shorts about health.
---

# 3D disease video

The result is an MP4 at 1080x1920 and 30 fps (delivered as a Higgsfield link) with narration and captions, a clean master without captions or sound, the scene script, the narration script with its fact check, and a production record. The video tells one causal chain: **what starts the disease → what it does inside the body → why it gets worse → how it can kill → what the viewer can do.** Every picture is built from Blender code and every motion follows the timing of a word in the narration, so the order of work is fixed: script and fact check, voice, word timings, scene, render.

This skill is the medical sibling of `3d-engineering-video` and reuses its whole pipeline:

- **The kit** (code) from `https://github.com/davidalfasunarna/3d-engineering-video-claude-skills`, folder `kit/`: scene core, captions, audio tools, render and QA scripts, `GUIDE.md`.
- **This skill's own files**, in the base directory shown when the skill loads (call it `SKILL_DIR`): `kit/med_extras.py` (anatomy, vessels, cells, microbes, HUD stage meter, heart trace), `kit/draft_words.py` (placeholder timings before the voice exists), `kit/med_gallery.py` (one still per helper), `references/` (disease catalog, medical safety rules, story structure, visual language), `examples/video-stroke-id/` (a complete job before the voice step).
- **Two companion skills:** `reference-short-teardown` (analysing a reference video) and `higgsfield-blender-render` (rendering on a rented GPU until the file is done). If they are not installed, read them from the cloned repo: `~/3dv-repo/skills/<name>/SKILL.md`.

The skill needs Claude with a Linux workspace (bash and Python) and the Higgsfield MCP connector. If either is missing, say what is missing and stop before any credits. Research, script and fact check can still be done and handed over.

Reply to the user in the language they write in. Indonesian and English narration are supported by the kit.

## 0. Set up the workspace

1. Install the kit and this skill's files:

   ```bash
   SKILL_DIR="<base directory shown when this skill loaded>"
   REPO=https://github.com/davidalfasunarna/3d-engineering-video-claude-skills
   [ -f ~/kit/VERSION ] || { git clone --depth 1 "$REPO" ~/3dv-repo && cp -r ~/3dv-repo/kit ~/kit; }
   cp "$SKILL_DIR"/kit/*.py ~/kit/ && cat ~/kit/VERSION
   ```

   If GitHub is unreachable, ask the user for a copy of the kit (a `kit/` folder, or `kit_tools.md` unpacked with `python3 make_bundle.py unpack kit_tools.md ~/kit`).
2. Check the tools: `python3 -c "import bpy, PIL, numpy; print(bpy.app.version_string)"` and `ffmpeg -version`. If `bpy` is missing: `pip install --break-system-packages bpy==5.3.0 pillow numpy` (Python 3.13, about 1 GB). After the first install run `bash ~/kit/selftest.sh` until `SELFTEST PASSED`. If package installs are blocked in this session, say so and continue with research and script only.
3. Check the Higgsfield connector: `generate_audio`, `sandbox_exec`, `media_upload`, `gpu_list_gpus`, `gpu_rent`. If missing, ask the user to connect Higgsfield.
4. Read the user's notes from earlier videos if they exist (a `worklog.md` in their Project or folder): next video number, approved voice and style, series colour code.
5. Read references one at a time, when the step needs them: `references/disease-index.md` first, then the one catalog entry, `references/medical-accuracy-and-safety.md` (always, before writing), `references/story-structure.md` (script), `references/visual-language.md` (scene). Read `~/kit/GUIDE.md` sections as in the engineering skill.
6. Create the job: `mkdir -p ~/jobs/videoNN && cp ~/kit/job.env.example ~/jobs/videoNN/job.env`, fill `NAME`, `SCENE`, `LANG_CODE`, `CAPTION_STYLE`, then `bash ~/kit/newjob.sh ~/jobs/videoNN && cp ~/kit/med_extras.py ~/kit/draft_words.py ~/jobs/videoNN/`. `med_extras.py` is a **job file**: it must travel to the sandbox and the GPU box with the scene.

## 1. Four ways in

| What the user gives | Language of the video | Start at |
|---|---|---|
| A topic (a disease name, "penyakit yang bikin gagal ginjal", "kenapa diabetes bisa amputasi") | ask which language if unclear; default to the user's language | 1A |
| A script in Indonesian or English | the script's language | 1B |
| A reference video | the other language unless they ask otherwise | 1C, then 1B |
| A disease not in the catalog | as above | 1A, researching the chain from tier-1 sources |

### 1A. From a topic

1. Find it in `references/disease-index.md` and read its catalog entry. If the topic is under "extra care" (suicide, self-harm, eating disorders, drug dosing), follow section 5 of `medical-accuracy-and-safety.md` and offer the safe shape instead.
2. Research the entry's **Verify** sources fresh with web search, plus the Indonesian angle (Kemenkes figures, local campaigns such as CERDIK, 3M Plus, SeGeRa Ke RS, CKG). Build the fact-check table: claim, source (organisation, title, year, URL), what the script says, simplification chosen.
3. Write the script on the eight beats of `references/story-structure.md` (hook, origin, mechanism, build-up, tipping point, damage, worst case, hope / action). 60 to 75 seconds. Continue at 1B step 2.

### 1B. From a script

1. Use the user's script as written. Without asking, you may write numbers as words, write abbreviations as spoken, and add pause punctuation; show the changes.
2. Split into `script.txt`, one sentence-picture per line: `S01|text`, with ` / ` phrase marks for the `phrases` caption style.
3. Estimate the duration (Indonesian syllables / 6.3 s, English words / 2.7 s, plus about 2 s). If much longer than 75 s, report and suggest cuts; never cut the user's script without permission.
4. **Medical fact check** (mandatory, also for the user's own script): every cause, mechanism, number, threshold, symptom, prevention and treatment claim against tier-1 or tier-2 sources. Report anything doubtful with its source and a proposed replacement line. Never change a claim silently. A claim that contradicts WHO / Kemenkes guidance is not produced.
5. Check the script against the safety rules: probability wording ("bisa", "jika tidak ditangani"), no treatment instructions beyond authority messages, no stigma, the hope / action beat and closing card present (add them as a proposal if the user's script lacks them).
6. Draft the visual plan: a table of line | set (BODY / ORGAN / VESSEL / CELL) | what is seen and what moves | label or number on screen. Use `references/visual-language.md` and the catalog entry's **Visual** line. Numbers on screen only from the fact-check table.

### 1C. From a reference video

1. Run `reference-short-teardown`: pace, caption style, cut rhythm, beat functions, and the list of what may be borrowed.
2. Treat every medical claim in the reference as a lead. Re-check each one from authority sources; drop or correct what fails and list the differences for the user.
3. Write new sentences in the target language on the reference's format grammar mapped to the eight beats. Do not copy its footage, audio, characters, or shock imagery. If the user wants a faithful translation of their own video, ask first and still fact-check.
4. Continue at 1B step 2; `CAPTION_STYLE` and camera rhythm follow the teardown.

## 2. Free preview of the plan (optional, before the gate)

If the look is the main risk (first video of the series, a new organ), make placeholder timings and CPU stills without spending credits:

```bash
cd ~/jobs/videoNN && python3 draft_words.py script.txt <id|en> && python3 <scene>.py none 270 480 4 x
python3 <scene>.py still 270 480 4 st/draft <a few seconds>
```

`words.json` from `draft_words.py` carries `"draft": true`. It is replaced by the real one in step 4 before final previews; cues written with `T()` follow automatically. For a first look at the vocabulary, `med_gallery.py` renders one still per helper (instructions in its header).

## 3. Gate before any credits are spent

Send one message with: the final script line by line, the fact-check table (short form: claim → source), the visual plan, the proposed voice, the estimated duration, the estimated voice and GPU credits, and the credit limits you ask for. Continue only after explicit approval of the limits. If the user already said "langsung buat saja" with limits named, go ahead and state your assumptions at the top of the report.

Costs (check live with the free tools `estimate_audio_cost` and `gpu_list_gpus`): voice about 0.47 credits per 100 characters per take, allow two takes; GPU L40S at about 71 credits per hour, box minutes ≈ frames / 0.74 / 60 + 15 (divide by 0.6 instead for scenes with many moving cells or per-frame bakes; `rbc_flow` with many cells counts). Ask for a limit of about 1.6 x the estimate. Never exceed the limit; stop and ask.

## 4. Voice and word timings (Higgsfield sandbox, free)

Exactly as in `3d-engineering-video` step 3 and `~/kit/GUIDE.md` section 3: default voice per language (Indonesian: Eleven v4 preset Marcus with `[quick, energetic pace] `; English: preset Cillian), `generate_audio` with `elevenlabs_v4`, `vo_prep.py`, `asr.py` + `align.py`, check the word count and the `diff` list, correct numbers and spelled abbreviations, bring `words.json` back and compare md5. A calm, serious voice suits most disease topics; if the user wants a different tone, run the audition. Do not re-run the transcription once the scene is being written.

Medical words often get misheard (aterosklerosis, trombosit, iskemik): check them in the `diff` list and fix the timing as GUIDE section 3 describes.

## 5. Scene and previews (workspace, free)

1. Start from `examples/video-stroke-id/stroke_video.py` (closest to a disease video) or the kit's `scene_template.py`. Load the kit files and `med_extras.py` with `exec`, as the example does.
2. Build one set per scale level at its own X offset and join them with hard cuts (`references/visual-language.md` sections 1 and 6). Keep the series colour code (section 2).
3. Cues only through `T(sentence, word, nth)`; the words must match `script.txt` exactly.
4. Run `python3 <scene>.py none 270 480 4 x` and check `project()` numbers: subject between 25% and 62% of the height, captions at 67 to 70% free, HUD strip 8 to 25%.
5. Preview in layers (GUIDE section 2) until the contact sheet is clean, plus the disease checklist in `visual-language.md` section 8. Look at the pictures yourself.
6. Run `python3 scene_check.py <scene>.py` after every change. The closing card is the only screen-fixed object allowed to stay to the end.
7. Look at every still once more with the safety eye: nothing gory, nothing that looks like a real person, no number that is not in the fact-check table, the disclaimer and sources readable on the closing card.

## 6. Render to a finished file

Run `higgsfield-blender-render`. When it packages the job, send `med_extras.py` with the other job files (job.env, scene, script.txt, keywords.txt); the box fetches only the engineering kit from GitHub.

## 7. Report and archive

Report conclusion first: links to the final video and the clean master, duration, voice; credits per item against the limit; what was checked (frame scan, colour, format, loudness, md5, sync); what Claude could not check (it has not heard the audio or watched the motion; list misheard words with seconds). Add a short publishing note for the user: put the sources and "Narasi menggunakan suara AI; edukasi umum, bukan pengganti nasihat dokter" in the description, and use the platform's AI-content label where it applies (`medical-accuracy-and-safety.md` section 6). Claude does not publish.

Archive where the user keeps things: `videoNN-production-record.md` (result, numbers, deviations, lessons), the job folder (`job.env`, `script.txt`, `keywords.txt`, `words.json`, scene, `med_extras.py` version used, previews, fact-check table), and the updated working notes. Propose general lessons for `visual-language.md` or new helpers for `med_extras.py`.
