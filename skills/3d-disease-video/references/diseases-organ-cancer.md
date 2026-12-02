# Catalog: lungs, digestive organs, cancers, brain, blood, pregnancy, environment and poisoning

Same schema as `diseases-cardiometabolic.md`.

Cancer videos follow one grammar: **a normal cell → DNA damage (a trigger) → the cell ignores the stop signals and divides → a lump (tumour) → it invades nearby tissue → it spreads through blood or lymph (metastasis) → organs fail**. The hope beat for cancer is almost always screening and early detection, plus the specific prevention (vaccine, stop smoking). Never present diet, herbs or supplements as a replacement for treatment (platform rule and plain safety).

---

### copd
**PPOK (penyakit paru obstruktif kronis).**
- **Cause and risk factors:** smoking (main), second-hand smoke, indoor smoke from cooking fuel, occupational dust, air pollution.
- **Chain:** years of smoke → airways are inflamed and produce mucus (chronic bronchitis) → walls between air sacs are destroyed (emphysema), the lungs lose their spring → air gets trapped, breathing out takes effort → less oxygen in, carbon dioxide stays → breathlessness on stairs, then walking, then at rest → flare-ups with infections → the right side of the heart strains.
- **Stages:** NORMAL · BATUK · SESAK · RUSAK · GAGAL NAPAS.
- **Kills by:** respiratory failure, often during a flare-up; heart failure.
- **Red flags:** severe breathlessness, blue lips, confusion or drowsiness, chest pain.
- **Prevention:** do not smoke / quit (at any age it helps), clean cooking fuel, masks for dust jobs, vaccines (influenza, pneumococcal).
- **Visual:** ORGAN lung `sicken` toward grey, CELL alveoli clusters where the walls `vanish` one by one and merge into larger empty spheres; smoke `particles` (`M_smoke`); HUD meter.
- **Verify:** WHO "COPD" fact sheet; GOLD report (latest year); PDPI.

### asthma
**Asma → serangan berat.**
- **Chain:** sensitive airways meet a trigger (allergen, smoke, cold air, infection, exercise) → the airway lining swells and makes mucus, the muscle around it tightens → the tube narrows → wheezing, breathlessness → in a severe attack too little air moves at all.
- **Kills by:** a severe attack with too little oxygen, often when help comes late or the reliever does not work.
- **Red flags:** cannot speak in full sentences, lips blue, reliever inhaler not helping, exhausted, drowsy: emergency.
- **Prevention:** regular controller treatment as prescribed, an asthma action plan, avoid triggers and smoke.
- **Visual:** VESSEL-style cut airway (`half_tube` with `M_tissue` and `M_tissue_in`): the wall thickens (`rescale` of an inner `half_tube`), mucus `level`, muscle ring tightening; air `particles` flow slowing.
- **Verify:** GINA report; WHO "Asthma" fact sheet.
- **Careful:** do not give inhaler doses; say "ikuti rencana dari dokter".

### gastritis-ulcer
**Maag → tukak lambung → perdarahan / perforasi.**
- **Cause:** *Helicobacter pylori* infection and NSAID painkillers used often are the main causes of ulcers; alcohol and smoking add to them. Stress and spicy food aggravate symptoms but are not the main causes of ulcers (say this carefully).
- **Chain:** the protective mucus layer of the stomach is weakened → acid attacks the lining → inflammation (gastritis) → a sore deepens into the wall (ulcer) → it erodes a vessel (bleeding: vomiting blood, black stool) or goes through the wall (perforation: acid and food leak into the belly).
- **Kills by:** heavy bleeding, perforation with peritonitis.
- **Red flags:** vomiting blood or "coffee grounds", black tarry stool, sudden severe belly pain, fainting.
- **Prevention:** avoid unsupervised regular painkillers, test and treat *H. pylori*, see a doctor for long-lasting symptoms.
- **Visual:** ORGAN stomach cut open (`half_tube` style wall), mucus layer as a thin `level` that thins, acid `particles` (`M_toxin` coloured yellow-green), ulcer crater (`sphere` in `M_tissue_in`) deepening, `burst` small for bleeding.
- **Verify:** ACG; WHO/IARC on *H. pylori*; PGI (Perkumpulan Gastroenterologi Indonesia).

### appendicitis
**Usus buntu (apendisitis) → pecah → peritonitis.** Emergency.
- **Chain:** the appendix opening is blocked (stool, swelling) → mucus and bacteria build up → it swells, inflames, pressure rises → blood supply is cut → the wall dies and bursts → infection spreads across the belly (peritonitis) → sepsis.
- **Kills by:** peritonitis and sepsis after rupture.
- **Red flags:** pain starting around the navel and moving to the lower right, worse with movement or coughing, fever, vomiting, rigid belly.
- **Treatment message:** surgery or medical treatment decided by doctors; do not take laxatives or press on it to "test it".
- **Visual:** ORGAN intestine segment (`tube` with `smooth_path`) and the appendix as a small `tube` that `rescale`s, `glow`s red, then `burst` with `bacterium` particles spreading.
- **Verify:** NHS; WSES guidelines.

### pancreatitis
**Pankreatitis akut.**
- **Cause:** gallstones and heavy alcohol use are the main causes; also very high triglycerides, some medicines.
- **Chain:** the pancreas outflow is blocked or irritated → digestive enzymes activate inside the pancreas → the gland starts digesting itself → severe inflammation, fluid leak → in severe cases the inflammation becomes body-wide (shock, lung and kidney failure).
- **Kills by:** systemic inflammation, organ failure, infected dead tissue.
- **Red flags:** severe upper belly pain going to the back, vomiting.
- **Visual:** ORGAN pancreas `glow`, enzyme `particles` attacking its own surface; BODY hotspots spreading.
- **Verify:** ACG / AGA guidance; NHS.

### lung-cancer
**Kanker paru.** A leading cancer killer worldwide and in Indonesia.
- **Cause and risk factors:** smoking (by far the main), second-hand smoke, radon, asbestos and other occupational exposures, air pollution, family history.
- **Chain:** carcinogens in smoke damage DNA of airway cells, again and again → one cell loses its brakes and divides without stopping → a tumour grows silently → it blocks an airway or invades vessels (cough, coughing blood, breathlessness, chest pain) → cells spread to brain, bone, liver.
- **Kills by:** lungs failing, spread to vital organs.
- **Red flags:** cough that does not go away, coughing blood, weight loss, hoarse voice, chest pain.
- **Prevention / detection:** do not smoke or quit; low-dose CT screening for high-risk smokers where available (rules vary).
- **Visual:** CELL a normal `cell` gets hit by smoke `particles`, its nucleus `sicken`s, then `swarm(cell, ...)` copies multiply (`M_tumor`); ORGAN lung with a lump `_wrinkle`d `sphere` growing.
- **Verify:** WHO/IARC GLOBOCAN (latest); Kemenkes cancer pages; USPSTF screening (US-specific).

### cervical-cancer
**Kanker serviks.** Almost entirely preventable.
- **Cause:** persistent infection with high-risk HPV types (sexually transmitted); smoking and weak immunity add risk.
- **Chain:** HPV infects cervix cells → most infections clear on their own → a persistent one changes cells over years (precancer) → untreated, it becomes cancer → invades nearby organs and spreads.
- **Kills by:** spread to the pelvis and other organs, kidney blockage, bleeding.
- **Prevention / detection:** HPV vaccine (Indonesia: national programme for school-age girls, now expanding; check the current scope), screening (IVA test, Pap smear, HPV DNA test), treat precancer early.
- **Visual:** CELL only: `virus` (small, many spikes) entering cells, cells changing colour step by step over a "years" HUD meter, a vaccine shield (`M_good` sphere) blocking the virus in the hope beat. No anatomical depiction of genitals.
- **Verify:** WHO "Cervical cancer" fact sheet and the elimination strategy (90-70-90); Kemenkes.

### breast-cancer
**Kanker payudara.** The most common cancer in women in Indonesia.
- **Chain:** a breast cell's DNA is damaged (age, genes such as BRCA, hormones, alcohol, obesity) → uncontrolled division → a lump → invasion into nearby tissue and lymph nodes under the arm → spread to bone, lung, liver, brain.
- **Kills by:** metastatic spread to vital organs.
- **Red flags:** a new lump, change in shape or skin (dimpling, orange-peel), nipple changes or discharge, a lump in the armpit.
- **Detection:** SADARI (breast self-examination) and SADANIS (clinical exam), mammography or ultrasound as advised; men can get it too.
- **Visual:** CELL set and BODY ghost with a small hotspot only; no realistic breast anatomy.
- **Verify:** WHO "Breast cancer" fact sheet; GLOBOCAN; Kemenkes SADARI/SADANIS.

### colorectal-cancer
**Kanker usus besar.**
- **Chain:** a small growth on the colon lining (polyp) → over years some polyps turn cancerous → the tumour bleeds or narrows the bowel → spreads to the liver and lungs.
- **Risk factors:** age, family history, red and processed meat, low fibre, obesity, inactivity, smoking, alcohol, inflammatory bowel disease.
- **Red flags:** blood in stool, change in bowel habits for weeks, unexplained weight loss, anaemia.
- **Detection:** screening (stool tests, colonoscopy) from the age advised locally; polyps found early can be removed before they become cancer.
- **Visual:** ORGAN gut `half_tube` with a polyp (`sphere` on the wall) that `rescale`s and turns `M_tumor`.
- **Verify:** WHO/IARC; national screening advice.

### liver-cancer
**Kanker hati.**
- **Chain:** chronic hepatitis B or C, alcohol, or fatty liver → cirrhosis → a malignant nodule grows → liver function fails, the tumour can bleed and spread.
- **Prevention:** hepatitis B vaccine, hepatitis testing and treatment, limit alcohol, healthy weight; ultrasound surveillance for people with cirrhosis.
- **Visual:** reuse fatty-liver / hepatitis-b visuals, then a `M_tumor` lump.
- **Verify:** WHO; IARC; EASL.

### anemia
**Anemia.**
- **Cause:** iron deficiency (most common: low intake, heavy periods, pregnancy, worms, gut bleeding), other deficiencies (B12, folate), chronic disease, inherited conditions (thalassaemia is common in parts of Indonesia), malaria.
- **Chain:** too few red cells or too little haemoglobin → less oxygen carried → tiredness, pale skin, breathlessness, fast heartbeat → the heart works harder → in severe cases heart failure; in pregnancy, risk to mother and baby; in children, slower development.
- **Kills by:** severe anaemia leading to heart failure, or the bleeding causing it.
- **Prevention:** iron-rich food, iron-folic acid supplements for adolescent girls and pregnant women per national programme (TTD), deworming, treat the cause.
- **Visual:** `rbc_flow` with fewer, paler discs (a second material `sicken`ed pale), oxygen dots (`M_good`) attached to each disc; HUD.
- **Verify:** WHO "Anaemia" fact sheet; Kemenkes TTD programme.
- **Careful:** do not equate anaemia with "darah rendah" (low blood pressure); clear up that confusion if relevant.

### dementia
**Demensia / Alzheimer.**
- **Chain (Alzheimer's):** abnormal proteins build up: amyloid plaques between neurons and tau tangles inside them → connections (synapses) fail → neurons die, starting in memory areas (hippocampus) → the brain shrinks → memory, language, judgement, then daily functions decline → in late stage, swallowing and movement fail.
- **Kills by:** complications: pneumonia (often from swallowing problems), infections, falls, malnutrition.
- **Risk reduction:** blood pressure control, no smoking, activity, hearing aids for hearing loss, social and mental activity, diabetes control (Lancet Commission lists modifiable risk factors).
- **Visual:** ORGAN brain `rescale` smaller with stronger `_wrinkle`; CELL neurons as `cell`s with `tube` branches (`M_nerve`) whose links `vanish` one by one, yellow plaque `particles` between them.
- **Verify:** WHO "Dementia" fact sheet; Lancet Commission on dementia (latest update); Alzheimer's Indonesia.
- **Careful:** respectful framing of people living with dementia and their carers.

### preeclampsia
**Preeklamsia.** A leading cause of maternal death.
- **Chain:** the placenta does not develop its blood vessels normally → it releases substances into the mother's blood that damage her vessel linings → high blood pressure and protein in urine after 20 weeks → vessels in brain, liver, kidneys are affected → seizures (eclampsia), stroke, liver bleeding, placental problems for the baby.
- **Kills by:** stroke, eclamptic seizures, organ failure, bleeding; risk for the baby too.
- **Red flags:** severe headache, vision changes, upper belly pain, sudden swelling of face or hands, seizures: emergency.
- **Prevention / detection:** antenatal checks with blood pressure and urine tests at every visit; low-dose aspirin for high-risk women only on a doctor's advice.
- **Visual:** BODY ghost (pregnant silhouette made by `rescale` of a belly `sphere`), VESSEL with pressure arrows; no realistic fetus imagery.
- **Verify:** WHO maternal health; POGI; Kemenkes KIA book.

### heatstroke
**Heatstroke (sengatan panas).**
- **Chain:** heat plus exertion or dehydration → sweating cannot cool the body enough → core temperature rises above about 40 °C → proteins and cells are damaged, the brain is affected (confusion), muscles break down, kidneys suffer → organ failure.
- **Kills by:** brain damage and multi-organ failure.
- **Red flags:** very high body temperature with confusion, slurred speech, collapse, hot skin (sweating may stop).
- **What to do (authority guidance):** call emergency services, move to shade, cool the person rapidly (water, fanning, ice packs on neck and armpits), give nothing by mouth if confused.
- **Visual:** BODY ghost colour `sicken` toward red-orange with a HUD thermometer (a `dial` style or a bar); CELL proteins as springy `tube`s that unfold.
- **Verify:** WHO "Heat and health" fact sheet; CDC heat illness.

### methanol
**Keracunan metanol (miras oplosan).** Recurrent mass poisonings in Indonesia.
- **Chain:** methanol is drunk (in bootleg or mixed alcohol) → the liver converts it to formaldehyde and then formic acid → formic acid poisons the cells' energy machinery and makes the blood acidic → the optic nerve is damaged (blurred vision, blindness) → brain damage, breathing failure. Symptoms can be delayed 12 to 24 hours, so people do not suspect it.
- **Kills by:** severe acidosis, brain damage, breathing failure.
- **Red flags:** after drinking: vision blurred or "snowfield", severe headache, belly pain, fast breathing, confusion: go to hospital immediately, even if symptoms seem mild.
- **Prevention:** do not drink unlicensed or mixed alcohol.
- **Visual:** CELL `particles` (`M_toxin`) entering a liver `cell`, changing colour to show conversion; ORGAN eye with the optic nerve `tube` `sicken`ing.
- **Verify:** WHO "Methanol poisoning" information note; Kemenkes outbreak notes.
- **Careful:** never explain how to distinguish or "make safe" bootleg alcohol; no dosing or quantities.

### glaucoma
**Glaukoma.** Silent cause of irreversible blindness.
- **Chain:** fluid in the eye drains poorly → pressure inside the eye rises (most types) → the optic nerve is slowly damaged → side vision disappears first, unnoticed → tunnel vision → blindness; acute angle-closure glaucoma is an emergency with eye pain, red eye, halos, vomiting.
- **Prevention / detection:** regular eye checks (especially over 40, family history, diabetes), lifelong treatment as prescribed; lost vision does not come back.
- **Visual:** ORGAN eye cut in half (`organ('eye')` + a `level_box` showing fluid pressure), the optic nerve `tube` fading; HUD "field of view" circle shrinking (a screen-fixed ring `rescale`).
- **Verify:** WHO "Blindness and vision impairment"; Perdami.
