# 3D Health Video: a Claude plugin for disease cause-and-effect shorts

A plugin with one skill, `3d-disease-video`, that makes short vertical videos (9:16, 60 to 75 seconds) explaining how a disease starts, what it does inside the body, why it gets worse, how it can kill, and what the viewer can do about it. The 3D pictures are built from Blender code, the narration is an AI voice, captions appear word by word, and every motion is timed to the words of the narration.

It is the medical sibling of [3D Engineering Video](https://github.com/davidalfasunarna/3d-engineering-video-claude-skills) and reuses that repo's kit (scene core, captions, audio tools, GPU render and QA scripts) and its two companion skills, `reference-short-teardown` and `higgsfield-blender-render`.

## What you can make

| You give Claude | Claude makes |
|---|---|
| A topic ("stroke", "DBD", "kenapa diabetes bisa amputasi") | researches it from WHO / Kemenkes sources, writes the script on an eight-beat cause-and-effect structure, fact-checks it, then makes the video |
| A script in Indonesian or English | fact-checks it (also your own script), proposes corrections, then makes the video |
| A reference video | a new video following only its format (pace, captions, cut rhythm), with a script rewritten from checked facts |

## What is inside

| Path | Contents |
|---|---|
| `skills/3d-disease-video/SKILL.md` | the workflow |
| `skills/3d-disease-video/references/disease-index.md` | 46 diseases, common and dangerous, with severity, sets and where to read more |
| `skills/3d-disease-video/references/diseases-*.md` | per disease: causes, the cause-and-effect chain, stages, how it kills, red flags, prevention, visuals, sources to verify, pitfalls (cardiometabolic, infectious, organs and cancers) |
| `skills/3d-disease-video/references/medical-accuracy-and-safety.md` | source hierarchy, fact-check table, wording, mandatory hope / action ending, no-gore picture rules, sensitive topics, platform notes |
| `skills/3d-disease-video/references/story-structure.md` | the eight beats, hooks, script rules, the plan shown before credits |
| `skills/3d-disease-video/references/visual-language.md` | four scale levels (body, organ, vessel, cell), colour code, medical idea → motion, frame layout, HUD, approved death-beat options |
| `skills/3d-disease-video/kit/med_extras.py` | Blender helpers on top of the kit: hologram body with organ anchors, stylised organs (heart, brain, lungs, kidneys, liver, stomach, pancreas, eye), cut-open arteries with plaque, clot, blood-cell flow, pile-up and rupture, cells, viruses, bacteria, particles, stage meter, heart-monitor trace, labels fixed to the screen, colour and size changes over time |
| `skills/3d-disease-video/kit/draft_words.py` | placeholder word timings from a script, for free CPU previews before the voice exists |
| `skills/3d-disease-video/kit/med_gallery.py` | one still per helper |
| `skills/3d-disease-video/examples/video-stroke-id/` | a complete Indonesian job before the voice step: script, key words, scene, draft timings, picture plan, fact check |
| `dist/3d-disease-video.zip` | the skill as a ZIP for upload in Claude |

## What you need

1. **Claude with skills and code execution turned on** (the skill runs in Claude's own Linux workspace; no Blender or GPU on your computer).
2. **A paid Higgsfield account connected to Claude as an MCP connector** (voice, audio sandbox, rented GPU). See the [Higgsfield MCP page](https://higgsfield.ai/mcp).
3. The two companion skills from [3D Engineering Video](https://github.com/davidalfasunarna/3d-engineering-video-claude-skills/tree/main/dist) (`reference-short-teardown`, `higgsfield-blender-render`). If they are not installed, the skill reads them from that repo's clone.

## Install

Pick one:

- **Claude app, plugin file:** open the `3d-health-video.plugin` file in a Claude chat and accept the plugin.
- **Claude app, skill only:** download `dist/3d-disease-video.zip`, then **Customize > Skills > + > Create skill > Upload a skill**, and turn it on.
- **Claude Code:** `/plugin marketplace add davidalfasunarna/3d-health-video-claude-skills`, then `/plugin install 3d-health-video@3d-health-video`.

On first use the skill clones the engineering kit and installs Blender as a Python module in the workspace (about 1 GB, a few minutes).

## Use

- "Buat video 3D sebab akibat hipertensi sampai stroke, bahasa Indonesia."
- "Make a 3D disease video about dengue warning signs from this script: ..."
- (with a video attached) "Pelajari video ini, buat versi baru tentang diabetes."

Claude researches and fact-checks, shows the script, the sources, the picture plan and the credit estimate, and waits for your approval before any credits are spent.

## Before you rely on it

- **Version 0.1, not yet used in a production.** The anatomy helpers and the example scene were executed end to end with a stand-in for Blender (no Python errors, framing numbers checked) but have not been rendered yet. Expect a few preview rounds on the first video, and report what needed fixing.
- **Health information, not medical advice.** Every video ends with warning signs, prevention, sources and a disclaimer. The skill refuses to state claims that contradict WHO or Kemenkes guidance and does not give treatment instructions beyond official messages.
- **Numbers go stale.** The catalog tells Claude where to check; it re-checks every number for every video.
- **Claude cannot hear or watch.** Listen to and watch the result before you publish. Disclose the AI voice in the description.

## License

GPL-3.0-or-later, like the engineering kit that the scene scripts run on (Blender asks that scripts using its Python API be shared under a GPL-compatible license). The license covers the code and documents, not the videos you make. Not affiliated with Anthropic, Higgsfield, ElevenLabs, the Blender Foundation, WHO or Kemenkes.
