# Story structure: cause, effect, worsening, death, hope

A disease short is a chain of causes told as pictures. The viewer must be able to say, after one watch: *what starts it, what it does inside the body, why it gets worse, how it can kill, and what I can do.*

## The eight beats (60 to 75 seconds)

| # | Beat | Share | What it does | Example line (stroke, ID) |
|---|---|---|---|---|
| 1 | **Hook** | 3-5 s | one true, checked, surprising fact or a flash-forward to the danger | "Satu menit stroke, satu koma sembilan juta sel otak bisa mati." |
| 2 | **Origin** | 5-8 s | the everyday cause or risk factor; ideally something the viewer has | "Dan sering semuanya berawal dari tekanan darah tinggi yang tidak terasa." |
| 3 | **Mechanism 1** | 8-12 s | first link inside the body, at the right scale | "Tekanan di atas seratus empat puluh per sembilan puluh terus menghantam dinding pembuluh darah." |
| 4 | **Mechanism 2-3** | 10-15 s | the slow build-up ("dari tahun ke tahun") | plaque, narrowing |
| 5 | **Tipping point** | 5-8 s | the sudden event, or the moment the body can no longer compensate | "Suatu hari, plak itu retak." |
| 6 | **Damage** | 8-12 s | what the organ / body experiences; the symptoms the viewer could see | weakness on one side, slurred speech |
| 7 | **Worst case** | 4-6 s | how it can end: permanent damage or death, said plainly, without gore, with "bisa / jika" | "...kerusakan otak bisa permanen, bahkan berakhir kematian." |
| 8 | **Hope / action** | 8-12 s | red flags + what to do now + prevention; ends on a short, positive, true line | "Karena sembilan dari sepuluh stroke bisa dicegah." |

Not every disease has a sudden tipping point (dementia, CKD, COPD). Then beat 5 is the moment of decompensation ("ginjal tinggal sepuluh persen", "napas habis saat berjalan") or a stage boundary on the stage meter.

## Script rules

- One line in `script.txt` = one sentence-picture = one change on screen. Break long sentences at commas into `/` phrases (captions).
- Numbers written out as words ("seratus empat puluh per sembilan puluh", "satu koma sembilan juta"); abbreviations written as they are spoken ("de-be-de" or simply "demam berdarah"; "SeGeRa ke RS" read as "segera ke rumah sakit"). The reason is technical (word timings) and in the kit's GUIDE section 3.
- Indonesian: everyday words first, the medical term second and only when it helps ("pembuluh darah", then "plak"). Avoid English medical jargon unless it is the common word ("stroke").
- English: plain words; one technical term per beat at most.
- Address the viewer directly in the hope beat ("cek tekanan darahmu" / "check your blood pressure"), not in the damage beats (do not say "your brain dies").
- Length budget: Indonesian about syllables / 6.3 seconds, English about words / 2.7 seconds, plus about 2 seconds. 60 to 75 seconds is the sweet spot (about 140 to 170 Indonesian words, 160 to 190 English words).
- Mark which lines can be cut if the voice runs long: usually one mechanism detail and one symptom.

## Hooks that work and stay honest

| Type | Example (verify the fact every time) |
|---|---|
| Speed of damage | "Satu menit stroke, satu koma sembilan juta sel otak bisa mati." |
| Silence | "Penyakit ini sering tidak terasa, sampai ginjalmu tinggal sebagian." |
| Everyday trigger | "Gigitan nyamuk di siang hari bisa membuat darahmu bocor dari pembuluhnya." (dengue plasma leakage, simplified) |
| Surprising location | "Serangan jantung biasanya dimulai di pembuluh selebar sedotan." |
| Myth correction | "Demam turun pada DBD justru bisa jadi fase paling berbahaya." |
| Rank | "Di Indonesia, penyakit ini pembunuh nomor satu." (name source and year on screen) |

Not allowed as hooks: fake urgency ("tonton sebelum dihapus"), invented statistics, a real person's illness or death, shock images.

## From a reference video

Use `reference-short-teardown` for the numbers (pace, caption style, cut rhythm, beats). Then map the reference's beats onto the eight beats above and write **new sentences from the fact check**. Medical reference videos are frequently wrong: treat every claim as a lead, keep only what survives the authority check, and list what was dropped and why in the plan you show the user.

## Topic only

1. Find the disease in `disease-index.md`; read its catalog entry.
2. Research the entry's **Verify** sources (fresh: numbers change), plus the national angle (Kemenkes, local prevalence, local names, local prevention campaigns such as CERDIK, 3M Plus, SeGeRa Ke RS, GERMAS, CKG cek kesehatan gratis).
3. Fill the eight beats with the chain, then write the script in the target language.
4. Build the fact-check table before showing the script.

## Plan you show the user (before any credits)

```
TOPIK: Stroke berawal dari tensi (ID, ~64 s, gaya caption: phrases)
RANTAI: tensi tinggi → dinding luka → plak → menyempit → retak → bekuan → otak kurang oksigen → sel mati → lumpuh sebelah → permanen/kematian → SeGeRa Ke RS + cek tensi
NASKAH: S01..S16 (lengkap)
VISUAL: tabel per baris: set (BODY/VESSEL/BRAIN), yang terlihat, yang bergerak, label/angka
FAKTA: tabel klaim | sumber | simplifikasi
SUARA: Marcus + [quick, energetic pace] (default ID)
BIAYA: suara ~x kredit, GPU ~y kredit, batas yang diminta z
```
