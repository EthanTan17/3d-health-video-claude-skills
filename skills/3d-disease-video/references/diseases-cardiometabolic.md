# Catalog: heart, vessels, metabolism, kidneys

How to use an entry: the **chain** is the spine of the script (one link is roughly one sentence-picture). The **stages** give the stage meter. **Kills by** is the death beat: say it plainly and without gore. **Red flags** and **prevention** are the turn toward hope at the end. **Verify** lists where to check every number before it goes on screen. Nothing here replaces the fact check of each video: guidelines and figures change.

Schema of every entry: Cause and risk factors · Chain · Stages · Kills by · Red flags · Prevention / early detection · Visual · Verify · Careful.

---

### hypertension
**Hipertensi (tekanan darah tinggi)**, "the silent killer": usually no symptoms.
- **Cause and risk factors:** age, family history, high salt intake, overweight, physical inactivity, alcohol, smoking, stress, diabetes, kidney disease.
- **Chain:** blood pushes on artery walls too hard, all the time → the inner lining (endothelium) is injured and the walls stiffen and thicken → plaque settles more easily in injured places (see atherosclerosis) → the heart must pump against higher pressure, its wall thickens (left ventricular hypertrophy) → small vessels in brain, kidney and eye are damaged → stroke, heart attack, heart failure, kidney failure, retinal damage.
- **Stages (meter):** NORMAL · TINGGI · HIPERTENSI · KERUSAKAN ORGAN · KRISIS.
- **Kills by:** stroke (blocked or burst artery), heart attack, heart failure, kidney failure. Hypertension is the leading single risk factor for stroke.
- **Red flags:** a reading of 180/120 mmHg or more with chest pain, shortness of breath, sudden severe headache, confusion, weakness on one side or vision loss is an emergency.
- **Prevention / detection:** measure blood pressure regularly (no symptoms, so measuring is the only way to know); less salt, regular activity, healthy weight, no smoking, limit alcohol; take prescribed medicine consistently.
- **Visual:** VESSEL set with pressure arrows (`arrow` + `pulse`) on the wall, the lining glowing (`glow`) where it is injured; ORGAN heart with `rescale(heart, ..., 1.15)` for a thick wall; BODY with hotspots on brain, heart and kidneys at once.
- **Verify:** WHO fact sheet "Hypertension" (definition 140/90 mmHg on two different days); Kemenkes P2PTM; national guideline (PERHI). The 180/120 crisis threshold: AHA / ESC.
- **Careful:** do not promise a "cure" through food alone; medicine is often needed. Never tell viewers to stop or change medication.

### atherosclerosis
**Aterosklerosis / kolesterol tinggi (dislipidemia).**
- **Cause and risk factors:** high LDL cholesterol, smoking, hypertension, diabetes, obesity, inactivity, age, family history.
- **Chain:** the artery lining is injured (pressure, smoke, sugar) → LDL particles slip into the wall and are oxidised → white cells (macrophages) swallow them and become foam cells → a fatty core grows under a fibrous cap = plaque → the lumen narrows and flow drops → a thin cap can crack → a clot forms on the crack and can block the artery in minutes.
- **Stages:** NORMAL · LEMAK · PLAK · MENYEMPIT · TERSUMBAT.
- **Kills by:** heart attack (coronary artery), stroke (carotid or brain artery), loss of blood to the legs (peripheral artery disease).
- **Red flags:** chest pain or pressure, one-sided weakness or speech trouble, painful cold leg.
- **Prevention / detection:** cholesterol check (lipid profile), stop smoking, diet low in saturated and trans fat, activity, treat blood pressure and sugar; statins when a doctor prescribes them.
- **Visual:** `artery` + `particles(..., M_plaque)` drifting into the wall, `plaque(... steps=...)` growing over the years, `lumen_lanes(..., mound=...)` + slower `rbc_flow`, `box` crack in `M_bad`, `clot`, `pileup`.
- **Verify:** WHO "Cardiovascular diseases (CVDs)"; AHA/ACC cholesterol guideline; Kemenkes.
- **Careful:** plaque builds over years to decades; say so ("dari tahun ke tahun"), do not imply one meal causes it.

### heart-attack
**Serangan jantung (infark miokard akut).** Emergency.
- **Cause:** almost always a clot on a cracked plaque in a coronary artery (see atherosclerosis); less often spasm or other causes.
- **Chain:** coronary plaque cracks → clot closes the artery → the heart muscle beyond it gets no oxygen → within minutes muscle cells start to die, and the damage spreads with time ("time is muscle") → the dying muscle can trigger a deadly rhythm (ventricular fibrillation) → the heart quivers instead of pumping → blood pressure collapses → cardiac arrest.
- **Stages:** PLAK · RETAK · TERSUMBAT · OTOT MATI · HENTI JANTUNG.
- **Kills by:** ventricular fibrillation / cardiac arrest, or pump failure (cardiogenic shock) when much muscle dies.
- **Red flags:** chest pain, pressure or tightness lasting minutes, spreading to arm, jaw, back; cold sweat, nausea, shortness of breath. Women, older people and people with diabetes may have milder or unusual symptoms.
- **What to do (only what authorities say):** call emergency services (Indonesia: 119), do not drive yourself if avoidable; CPR and an AED if the person collapses and is not breathing normally.
- **Visual:** ORGAN heart with `coronary_l` turning dark (`sicken`) beyond a `clot`; a dead zone on the ventricle (a `sphere` in `M_dead` parented to the heart, `rescale` growing); `beat(heart, ..., bpm=110)` then stop calling `beat`; `ecg(..., vf_at=..., flat_at=...)` on the HUD for the death beat.
- **Verify:** WHO CVD fact sheet; AHA "Warning signs of a heart attack"; Kemenkes PJK; PSC 119 (Kemenkes).
- **Careful:** do not tell viewers to take any specific medicine (aspirin advice depends on the person); say "ikuti arahan petugas 119 / dokter".

### heart-failure
**Gagal jantung.**
- **Cause:** past heart attack, long-standing hypertension, valve disease, cardiomyopathy, diabetes, alcohol.
- **Chain:** the heart muscle is weakened or stiff → each beat pushes out less blood → the body holds salt and water to compensate → fluid backs up into the lungs (breathlessness, worse lying flat) and legs (swelling) → the heart enlarges and works harder, which weakens it further (vicious circle) → organs get too little blood.
- **Stages:** RISIKO · LEMAH · BENGKAK · SESAK · GAGAL.
- **Kills by:** fluid in the lungs (acute pulmonary oedema), deadly rhythms, failure of kidneys and other organs.
- **Red flags:** breathlessness at rest or waking at night gasping, rapid weight gain from fluid, swelling of legs, fainting.
- **Prevention:** control blood pressure, sugar, cholesterol; treat after a heart attack; follow medicine and fluid/salt advice.
- **Visual:** heart `rescale` up (dilated), `beat` with small `amp`; lungs filling with a `level_box` + `water_body` in bluish fluid; BODY legs swelling (`rescale` on overlay tubes).
- **Verify:** AHA / ESC heart-failure pages; NHS.

### stroke-ischemic
**Stroke iskemik (penyumbatan).** About 80 to 85 percent of strokes (national guideline as cited by RSUP Kariadi, 2026).
- **Cause and risk factors:** hypertension (the leading one), atrial fibrillation (clots from the heart), atherosclerosis of neck and brain arteries, diabetes, smoking, high cholesterol, inactivity, obesity.
- **Chain:** plaque in a neck or brain artery, or a clot travelling from the heart → the artery is blocked → the brain area it feeds gets no oxygen → neurons die quickly (Kemenkes cites 1.9 million brain cells per minute) → the functions of that area stop: the opposite side of the body weakens, speech, vision → permanent disability or death if large.
- **Stages:** NORMAL · TENSI · PLAK · SUMBAT · STROKE.
- **Kills by:** large brain damage, brain swelling pressing on the brainstem, complications (pneumonia, clots).
- **Red flags (Indonesia):** **SeGeRa Ke RS** = Senyum tidak simetris, Gerak separuh tubuh melemah tiba-tiba, bicaRa pelo, Kebas separuh tubuh, Rabun mendadak, Sakit kepala hebat mendadak. International: FAST / BE-FAST.
- **Prevention:** control blood pressure, sugar, cholesterol, stop smoking, activity; Kemenkes: about 90 percent of strokes are preventable through risk-factor control.
- **Visual:** the example job `examples/video-stroke-id/`.
- **Verify:** WHO "Stroke" fact sheet; Kemenkes (sehatnegeriku.kemkes.go.id, World Stroke Day releases); PERDOSNI.
- **Careful:** never advise home remedies ("tusuk jari", minum, pijat): Kemenkes-quoted neurologists explicitly warn against them. Say "segera ke rumah sakit".

### stroke-hemorrhagic
**Stroke perdarahan.**
- **Cause:** a weakened small artery bursts under long-standing high pressure, or an aneurysm / malformation ruptures.
- **Chain:** years of high pressure weaken small brain arteries → one bursts → blood spills into or around the brain → the pool presses on brain tissue and raises pressure inside the skull → tissue is damaged by pressure and lack of flow → the brainstem can be compressed.
- **Stages:** TENSI · DINDING LEMAH · PECAH · PERDARAHAN · TEKANAN OTAK.
- **Kills by:** pressure on the brainstem (breathing and heartbeat centres).
- **Red flags:** sudden "worst headache of my life", vomiting, collapse, plus SeGeRa Ke RS signs.
- **Visual:** thin vessel on the brain `artery` → `burst(...)` with a stylised pool; `rescale` of a `sphere` pool pressing; HUD warning.
- **Verify:** WHO Stroke; AHA; PERDOSNI.

### aneurysm
**Aneurisma (pembuluh menggelembung).** Aorta (belly, chest) or brain.
- **Cause:** weak vessel wall: age, smoking, hypertension, genetics, atherosclerosis.
- **Chain:** the wall weakens → it bulges like a balloon → the bulge grows, usually silently → the wall thins → it can tear (dissection) or burst → massive internal bleeding.
- **Kills by:** rupture with internal bleeding (aorta) or bleeding into the brain (subarachnoid haemorrhage).
- **Red flags:** sudden tearing pain in chest/back/belly, sudden worst headache.
- **Prevention / detection:** stop smoking, control blood pressure; screening ultrasound for some groups (country-specific, check).
- **Visual:** `half_tube` with a section swelling: a `sphere` bulge on the wall, `rescale` up, thinning by `sicken` toward pale; `burst`.
- **Verify:** NHS / AHA aneurysm pages; screening rules are country-specific.

### dvt-pe
**Trombosis vena dalam → emboli paru.** Emergency.
- **Cause and risk factors:** long immobility (long trips, bed rest), surgery, cancer, pregnancy, hormonal pills, previous clot, dehydration.
- **Chain:** slow flow in a deep leg vein → a clot forms → leg swelling and pain → a piece breaks off and travels with the blood → through the heart → it lodges in a lung artery → part of the lung gets blood but no exchange; the right heart strains.
- **Kills by:** a large clot blocking lung arteries: sudden heart strain and collapse.
- **Red flags:** one swollen painful calf; sudden breathlessness, chest pain worse on breathing in, coughing blood, fainting.
- **Prevention:** move and flex calves on long trips, hydrate, follow clot-prevention advice after surgery.
- **Visual:** VESSEL vein (`artery(..., m=M_vein)`), `clot` grows, then a small clot `travel`s along the path to an ORGAN lung set (hard cut), lung area `sicken`.
- **Verify:** WHO / CDC VTE pages; NHS.

### diabetes-t2
**Diabetes melitus tipe 2 (kencing manis).**
- **Cause and risk factors:** overweight (especially belly fat), inactivity, family history, age, history of gestational diabetes, diet high in refined sugar and calories.
- **Chain:** cells stop responding well to insulin (insulin resistance) → glucose stays in the blood → the pancreas makes more insulin, then gets tired → blood sugar stays high for years → sugar damages vessel linings, small (eyes, kidneys, nerves) and large (heart, brain, legs) → blindness, kidney failure, numb feet and wounds that do not heal, heart attack, stroke.
- **Stages:** NORMAL · PRA-DIABETES · DIABETES · KOMPLIKASI · GAGAL ORGAN.
- **Kills by:** heart attack and stroke (most common), kidney failure, infections, very high or very low sugar crises.
- **Red flags:** very thirsty, urinating a lot, weight loss, blurred vision, slow-healing wounds; confusion, deep fast breathing or fruity breath (DKA) is an emergency.
- **Prevention / detection:** check blood sugar (fasting / HbA1c), healthy weight, activity, less sugary drinks; take treatment as prescribed.
- **Visual:** CELL set: a `cell` with "door" (a small `box` gate) that insulin (`sphere` keys) opens; when resistant, gate stays shut and `particles(..., M_sugar, shape='cube')` pile up outside; VESSEL with sugar cubes in the flow and lining glowing; BODY hotspots eyes, kidneys, feet.
- **Verify:** WHO "Diabetes" fact sheet; IDF Atlas (latest edition); Kemenkes / PERKENI.
- **Careful:** type 1 diabetes is a different disease (autoimmune) and not caused by lifestyle: never blame people with type 1.

### diabetic-foot
**Luka kaki diabetes → infeksi → amputasi.**
- **Chain:** high sugar damages nerves (feet go numb) and vessels (less blood) → a small blister or cut goes unnoticed → it heals poorly → bacteria enter → infection spreads into deep tissue and bone → tissue dies (gangrene) → amputation, or sepsis.
- **Kills by:** sepsis from the infected foot.
- **Red flags:** a foot wound that is red, warm, swollen, smelly, or black skin; fever.
- **Prevention:** look at your feet every day, proper footwear, control sugar, treat any wound early.
- **Visual:** BODY foot hotspot; CELL `bacterium` `swarm`; tissue `sicken` toward `M_dead` colour (stylised, never realistic gangrene).
- **Verify:** IWGDF guidance; WHO diabetes; PERKENI.
- **Careful:** never show realistic wounds or amputation; keep it schematic.

### dka
**Ketoasidosis diabetik.** Emergency, mostly type 1 but can occur in type 2.
- **Chain:** too little insulin → cells cannot use glucose and starve → the body burns fat fast → ketones flood the blood and make it acidic → vomiting, dehydration, deep rapid breathing → confusion, coma.
- **Kills by:** severe acidosis, dehydration, dangerous potassium levels, brain swelling.
- **Red flags:** vomiting, belly pain, deep fast breathing, fruity breath, drowsiness in a person with diabetes.
- **Verify:** ADA / NHS DKA pages.

### obesity
**Obesitas.**
- **Chain:** long-term energy surplus + inactivity (plus genes, sleep, medicines, environment) → fat accumulates, especially around organs (visceral) → fat tissue releases inflammatory signals and fatty acids → insulin resistance, high blood pressure, abnormal cholesterol, fatty liver, sleep apnoea, joint wear → diabetes, heart disease, stroke, some cancers.
- **Kills by:** the diseases it drives (cardiovascular, diabetes, cancers).
- **Visual:** BODY with a translucent belly layer growing (`rescale` on a `sphere` around the abdomen), organs inside glowing.
- **Verify:** WHO "Obesity and overweight" fact sheet (BMI thresholds; Asian cut-offs differ: check Kemenkes).
- **Careful:** no shaming, no "lazy" framing, no before/after body mockery; never give calorie targets or diet plans. Focus on health, not appearance.

### fatty-liver
**Perlemakan hati (MASLD/NAFLD) → hepatitis → sirosis.**
- **Chain:** excess fat (overweight, diabetes, alcohol) builds up in liver cells → inflammation (steatohepatitis) → scarring (fibrosis) → the liver becomes hard and lumpy (cirrhosis) → blood backs up (portal hypertension), the liver fails, cancer risk rises.
- **Stages:** NORMAL · BERLEMAK · RADANG · FIBROSIS · SIROSIS.
- **Kills by:** liver failure, bleeding from swollen veins in the gullet, liver cancer.
- **Visual:** ORGAN liver: `sicken` pink → yellow (fat), then `_wrinkle` stronger and colour toward `M_scar` (cirrhosis), `rescale` smaller.
- **Verify:** AASLD / EASL; WHO; note the 2023 renaming NAFLD → MASLD.

### gout
**Asam urat (gout).**
- **Chain:** uric acid builds up (genes, kidneys excrete too little, purine-rich food, alcohol, sugary drinks, some medicines) → needle-shaped crystals form in a joint (often the big toe) → immune cells attack the crystals → sudden very painful, red, swollen joint → repeated attacks damage joints and can form lumps (tophi); uric acid can also form kidney stones.
- **Kills by:** gout itself is rarely fatal; it travels with kidney disease and cardiovascular risk. Frame as "can worsen", not "deadly".
- **Visual:** CELL crystals = thin `box` needles (`particles(..., shape='cube')` scaled long) in a joint space; white cells `swarm` + `glow` red.
- **Verify:** ACR / EULAR, NHS.

### ckd
**Penyakit ginjal kronis → gagal ginjal.**
- **Cause:** diabetes and hypertension (the two biggest), glomerular diseases, repeated infections, stones, some painkillers used for a long time without advice, genetic conditions.
- **Chain:** high sugar and pressure damage the tiny filters (glomeruli) → protein leaks into urine → filters scar and are lost one by one, silently → waste and fluid build up in the blood → swelling, high potassium, anaemia, weak bones → end stage: dialysis or transplant needed.
- **Stages:** NORMAL · STADIUM 1-2 · STADIUM 3 · STADIUM 4 · STADIUM 5.
- **Kills by:** high potassium stopping the heart, fluid in the lungs, uraemia, cardiovascular disease.
- **Red flags:** foamy urine, swelling, less urine, tiredness, itching, breathlessness.
- **Prevention / detection:** urine and blood test (eGFR, albumin) for people with diabetes or hypertension; control both; avoid unsupervised long-term painkiller use.
- **Visual:** ORGAN kidney with filters as small `cell`-like spheres inside a cut patch (`patch`), going dark one by one (`sicken` on separate materials with staggered times), `rescale` kidneys smaller.
- **Verify:** KDIGO; WHO; PERNEFRI.
