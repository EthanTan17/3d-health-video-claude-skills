# Medical accuracy and safety rules

A disease video is health information that strangers will act on. These rules are not optional and apply to every script, whether the user wrote it, a reference video suggested it, or Claude researched it.

## 1. Sources, in order of trust

1. **Health authorities:** WHO fact sheets and reports; Kemenkes RI (kemkes.go.id, sehatnegeriku.kemkes.go.id, P2P / P2PTM pages, Survei Kesehatan Indonesia); CDC; NHS; national guidelines (PNPK, Kemenkes); for numbers: WHO Global Health Estimates, GLOBOCAN, WHO Global TB Report, IDF Atlas.
2. **Professional societies and their guidelines:** PERKI, PERDOSNI, PERKENI, PERNEFRI, PDPI, IDAI, POGI, PERHI; AHA/ACC, ESC, KDIGO, GINA, GOLD, ADA.
3. **Peer-reviewed reviews** (PubMed / PMC) and textbooks for mechanisms.
4. **Large hospital patient pages** (Mayo Clinic, Cleveland Clinic, RS vertical/government hospitals) for wording, not for numbers.
5. Not sources: news aggregators, health blogs, other creators' videos, marketplace sellers, AI summaries. A reference video's claims are **leads only**.

Every claim of cause, mechanism, number, threshold, symptom, prevention or treatment goes in the fact-check table (`claim | source (title, organisation, year, URL) | what the script says | simplification chosen`). A number may appear on screen or in narration only if it is in that table with a source from tiers 1 to 2. Name the source and year on screen for any statistic ("Sumber: Kemenkes, SKI 2023").

Re-check, do not recall: statistics, rankings, thresholds (blood pressure, blood sugar, BMI), vaccine programmes and emergency numbers change. Search each time.

## 2. Wording

- **Probability, not destiny.** "bisa", "meningkatkan risiko", "pada kasus berat", "jika tidak ditangani". Never "pasti mati", "pasti kena". The death beat says what *can* happen when the chain is not interrupted.
- **Mechanism simplifications are fine if they stay true.** "Dinding pembuluh luka" for endothelial injury is fine; "lemak menyumbat pembuluh seperti pipa kotor" is fine as an analogy if the next line says plaque grows inside the wall. Record each simplification in the table.
- **No treatment instructions beyond authority messages.** Allowed: "segera ke IGD / hubungi 119", "periksa ke puskesmas", "minum obat sesuai resep dokter", "jangan berhenti minum obat tanpa bicara dengan dokter", first-aid steps that WHO / Kemenkes / Red Cross publish (CPR, wound washing for rabies, ORS for diarrhoea, cooling for heatstroke). Not allowed: drug names with doses, how to adjust medication, which antibiotic to take, supplement or herbal cures, "detox".
- **No contradicting health authorities** on prevention, transmission, vaccines, or treatment (this is also the core of YouTube's medical misinformation policy: prevention, treatment and denial misinformation). No "doctors don't want you to know", no conspiracy framing.
- **No stigma.** Person-first language ("orang dengan HIV", "penderita diabetes" is acceptable, "orang dengan obesitas" better than "orang gemuk"). No blame, no moral framing, no linking a disease to a religion, ethnicity, region or sexuality. Do not imply type 1 diabetes, cancers, or infections are the person's fault.
- **No fearmongering for views.** The hook may be dramatic (a true, checked fact), but every video ends with what the viewer can do. Proportion: a rare complication must be called rare.

## 3. The ending is mandatory

Every video ends with a **hope / action beat** of at least two lines: how to detect it early, how to prevent it, and when to get help. Then a closing card with:

- the key action line (e.g. "Cek tekanan darah secara rutin"),
- "Edukasi umum, bukan pengganti nasihat dokter." (or "General education, not medical advice."),
- the main sources ("Sumber: Kemenkes RI, WHO").

For emergencies (stroke, heart attack, sepsis, DBD warning signs, rabies bites, poisoning) include the local emergency action. Indonesia: medical emergency number **119** (PSC 119, Kemenkes; also reachable from the SATUSEHAT Mobile app per Kemenkes). For other countries, look the number up; never guess.

## 4. Pictures

- **Stylised, never gory.** Hologram body, coloured organs, cut-away vessels, cells and microbes. No realistic wounds, blood spray, corpses, open surgery, gangrene, rotting flesh, needles into skin, or vomiting.
- **Death is symbolic:** the HUD heart trace going flat (`ecg`), the hologram fading (`sicken` the ghost to grey, `blackout`), the stage meter reaching its last block, a hotspot going out. Never a body lying dead, never a funeral, never a named real person.
- **No real people.** No celebrities or public figures who had the disease, no real patients' faces, no photos. Characters are the faceless ghost body.
- **Children and pregnancy:** silhouettes only; no fetus imagery; no child in distress.
- **Genitals / breasts:** never depicted anatomically; use cell-level pictures (cervical, breast, prostate cancers).
- **Numbers on screen** only from the fact-check table (as in the engineering kit).

## 5. Topics that need extra care or a different shape

- **Suicide, self-harm, eating disorders:** do not make a "how it kills" chain about these. If the user asks, offer a different video: warning signs, how to support someone, where to get help (Indonesia: Kemenkes Healing119, 119 extension 8 or healing119.id, active as of late 2026; re-check before publishing). Follow safe-messaging guidelines: no methods, no details, no glorification.
- **Drugs and poisoning:** explain harm and danger signs; never quantities, mixing, "safe" use, or how to obtain.
- **Vaccines:** only authority-aligned content. If a script questions vaccine safety against WHO / Kemenkes guidance, stop and tell the user why.
- **Cancer:** never suggest diet, fasting, herbs or supplements instead of treatment (explicitly covered by platform policy).
- **Outbreak topics (e.g. a current outbreak):** check the latest official situation report the same day; dated facts get a date on screen.

## 6. Platform and disclosure notes

- **YouTube** removes content that contradicts local health authorities or WHO on prevention, treatment or existence of specific conditions, with exceptions for educational context. Its altered-or-synthetic-content disclosure is required for *realistic* AI content; clearly animated content generally does not require it, but AI-generated narration and an AI-assisted script are worth disclosing in the description anyway for a health channel ("Narasi: suara AI. Naskah diperiksa dengan sumber Kemenkes/WHO."). Re-check the current rules before advising the user; they change.
- **TikTok / Instagram:** label AI-generated content where the platform asks for it; health misinformation rules are similar. Do not promise reach or monetisation.
- Claude does not post anything. The user publishes.

## 7. When to stop and ask

Stop before spending credits and ask the user when:

- their script contains a claim that the fact check could not support or that contradicts an authority (show the claim, the source, and a corrected line);
- the topic falls under section 5;
- the reference video they want followed relies on shock imagery, a real patient, or a cure claim (follow its format, not those elements, and say so).
