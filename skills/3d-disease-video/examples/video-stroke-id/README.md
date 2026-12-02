# Example job: "Stroke berawal dari tensi" (Indonesian)

A complete disease job **before** the voice step: script, key words, job settings, the scene script, a draft `words.json` made with `kit/draft_words.py`, and the fact check below. It has not been voiced or rendered yet. The scene was executed end to end with a stand-in for Blender (no Python errors; framing numbers printed in mode `none`); its look has not been seen. Treat the first CPU previews as the real test.

| File | Contents |
|---|---|
| `job.env` | name, scene, language `id`, caption style `phrases`, tail 2.2 s |
| `script.txt` | 16 lines, 149 words; ` / ` marks the caption phrases |
| `keywords.txt` | one yellow key word per line (only used by the `cards` style) |
| `words.json` | **draft** timings (`"draft": true`, 61.7 s of voice). Replace with the real one from `asr.py` + `align.py` |
| `stroke_video.py` | BODY / VESSEL / BRAIN sets joined by hard cuts, stage meter, symptoms, closing cards |

## Try it on CPU (free)

```bash
bash ~/kit/newjob.sh ~/jobs/stroke && cp <skill dir>/examples/video-stroke-id/* <skill dir>/kit/med_extras.py ~/jobs/stroke/ && cd ~/jobs/stroke
python3 stroke_video.py none 270 480 4 x                       # framing numbers only
python3 stroke_video.py still 270 480 4 st/r1 1.5 6 10 16 22 27 31 36 41 46 52 58 62
```

## Picture per line

| Line | Set | What is seen and what moves | On screen |
|---|---|---|---|
| S01 | BRAIN (close) | dark zone on the brain glowing red (flash-forward) | 1,9 JUTA SEL OTAK / MENIT |
| S02 | BODY | hologram person, brain hotspot pulses on "tinggi", push toward the head | stage meter appears: NORMAL → TENSI; TANPA GEJALA |
| S03 | VESSEL | cut-open artery, fast flow; arrows hammer the wall on "menghantam" | 140/90 mmHg ATAU LEBIH |
| S04 | VESSEL | red injury spot on "luka"; yellow particles on "kolesterol"; plaque starts on "menempel" | |
| S05 | VESSEL | plaque grows in three steps on "plak", "tahun" (2nd), "tebal" | PLAK; meter → PLAK |
| S06 | VESSEL | two squeezed lanes, slow flow | MENYEMPIT |
| S07 | VESSEL (closer) | red crack on the plaque top on "retak" | |
| S08 | VESSEL | clot grows on "bekuan", closes on "sepenuhnya"; cells pile up | BEKUAN DARAH; meter → SUMBAT |
| S09 | BRAIN | small clot in a surface artery; zone starts darkening on "oksigen" | KURANG OKSIGEN |
| S10 | BRAIN | zone grows and darkens to "menit" (2nd) | meter → STROKE |
| S11 | BODY | right arm and leg turn grey on "lemah" | SENYUM MIRING / LEMAH SEBELAH / BICARA PELO |
| S12 | BODY | dark veil on "kematian" | KERUSAKAN PERMANEN |
| S13 | BODY | veil lifts | PENYEBAB KEMATIAN NO. 1 DI INDONESIA + source |
| S14 | BODY | | SeGeRa Ke RS card |
| S15 | BODY | green cuff on the arm on "cek" | CEK TEKANAN DARAH SECARA RUTIN |
| S16 | BODY | | 9 DARI 10 STROKE BISA DICEGAH + disclaimer + sources |

## Fact check (checked December 2026; re-check before producing)

| Claim in the script | Source | Simplification |
|---|---|---|
| 1.9 million brain cells can die every minute of a stroke (S01) | Kemenkes, "Cegah Stroke dengan Aktivitas Fisik", sehatnegeriku.kemkes.go.id, 25 Oct 2024 | "sel otak" for neurons |
| Hypertension often has no symptoms (S02) | WHO hypertension fact sheet; WHO EMRO "silent killer" | |
| Hypertension = 140/90 mmHg or higher (S03) | WHO hypertension fact sheet (two readings on different days) | "di atas" rounded: the label says "ATAU LEBIH" |
| High pressure injures the vessel wall, plaque forms in injured places, grows over years (S03-S05) | AHA / WHO CVD pages; textbook pathophysiology of atherosclerosis | endothelial injury = "dinding luka" |
| Plaque can crack and a clot forms and blocks the artery (S07-S08) | AHA atherothrombosis; WHO stroke fact sheet (blocked artery) | thrombosis on the plaque shown in a neck artery; embolism not shown |
| The brain area behind the blockage loses oxygen and nerve cells die (S09-S10) | WHO stroke fact sheet; RSUP Kariadi / national guideline summary (2026) | |
| Signs: crooked smile, one-sided weakness, slurred speech (S11) | Kemenkes "SeGeRa Ke RS" (27 Oct 2023) | three of six signs in narration, all six on the card |
| Large untreated stroke can cause permanent damage or death (S12) | WHO stroke fact sheet | |
| Stroke is the leading cause of death in Indonesia (S13) | Kemenkes 25 Oct 2024: 18.5% of deaths (SKI 2023); Kemenkes 27 Oct 2023: 19.42% (IHME 2019) | source and year on the card |
| Go to hospital immediately when signs appear suddenly (S14) | Kemenkes SeGeRa Ke RS | no home remedies |
| About 90% of strokes are preventable by controlling risk factors (S16) | Kemenkes 25 Oct 2024 and 27 Oct 2023 | "sembilan dari sepuluh" |
