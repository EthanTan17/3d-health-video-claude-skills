# Disease index

One line per disease the skill has a ready cause-and-effect chain for. Pick the topic here, then read only its entry in the catalog file named in the last column (`grep -n "^### <id>" references/diseases-*.md`).

Severity: **C** = common, usually manageable, but can worsen into something dangerous when ignored. **D** = dangerous, a leading cause of death or disability, or quickly fatal without care. **E** = emergency, minutes to hours matter.

Set: which scale levels carry the story (see `visual-language.md`): BODY (hologram person), ORGAN, VESSEL (cut-open artery or tube), CELL (cells, microbes, particles).

| id | Indonesian name | Severity | Spreads person to person | Main sets | File |
|---|---|---|---|---|---|
| hypertension | Hipertensi (darah tinggi) | C → D | no | BODY, VESSEL, ORGAN (heart, brain, kidney) | diseases-cardiometabolic.md |
| atherosclerosis | Aterosklerosis / kolesterol tinggi | C → D | no | VESSEL | diseases-cardiometabolic.md |
| heart-attack | Serangan jantung (infark miokard) | E | no | VESSEL, ORGAN heart | diseases-cardiometabolic.md |
| heart-failure | Gagal jantung | D | no | ORGAN heart, lung, BODY | diseases-cardiometabolic.md |
| stroke-ischemic | Stroke penyumbatan | E | no | VESSEL, ORGAN brain, BODY | diseases-cardiometabolic.md |
| stroke-hemorrhagic | Stroke perdarahan / pecah pembuluh | E | no | VESSEL, ORGAN brain | diseases-cardiometabolic.md |
| aneurysm | Aneurisma aorta / otak | D → E | no | VESSEL | diseases-cardiometabolic.md |
| dvt-pe | Trombosis vena dalam → emboli paru | E | no | VESSEL (vein), ORGAN lung | diseases-cardiometabolic.md |
| diabetes-t2 | Diabetes melitus tipe 2 | C → D | no | CELL (glucose, insulin), VESSEL, BODY | diseases-cardiometabolic.md |
| diabetic-foot | Luka kaki diabetes → amputasi | D | no | BODY, VESSEL, CELL (bacteria) | diseases-cardiometabolic.md |
| dka | Ketoasidosis diabetik | E | no | CELL, BODY | diseases-cardiometabolic.md |
| obesity | Obesitas | C → D | no | BODY, ORGAN liver/heart | diseases-cardiometabolic.md |
| fatty-liver | Perlemakan hati → sirosis | C → D | no | ORGAN liver | diseases-cardiometabolic.md |
| gout | Asam urat (gout) | C | no | CELL (crystals), BODY joint | diseases-cardiometabolic.md |
| ckd | Penyakit ginjal kronis / gagal ginjal | D | no | ORGAN kidney, VESSEL | diseases-cardiometabolic.md |
| dengue | Demam berdarah dengue (DBD) | C → E | via mosquito | CELL (virus), VESSEL (leak), BODY | diseases-infectious.md |
| typhoid | Demam tifoid (tifus) | C → D | via food/water | ORGAN intestine, CELL bacteria | diseases-infectious.md |
| diarrhoea | Diare → dehidrasi | C → E (children) | yes, food/water | CELL, BODY | diseases-infectious.md |
| pneumonia | Pneumonia (radang paru) | D | yes | ORGAN lung, CELL | diseases-infectious.md |
| tuberculosis | Tuberkulosis (TBC) | D | yes, airborne | ORGAN lung, CELL bacteria | diseases-infectious.md |
| hiv | HIV → AIDS | D | yes, blood/sex/birth | CELL (immune cells) | diseases-infectious.md |
| hepatitis-b | Hepatitis B → sirosis → kanker hati | D | yes, blood/sex/birth | ORGAN liver, CELL virus | diseases-infectious.md |
| malaria | Malaria | D → E | via mosquito | CELL (red cells, parasite), ORGAN brain | diseases-infectious.md |
| sepsis | Sepsis (infeksi menyebar) | E | no (the infection may) | BODY, VESSEL, CELL | diseases-infectious.md |
| tetanus | Tetanus dari luka | D | no | CELL (toxin), BODY | diseases-infectious.md |
| rabies | Rabies | E (fatal once symptomatic) | via animal bite | CELL virus, nerve path | diseases-infectious.md |
| leptospirosis | Leptospirosis (banjir, urine tikus) | D | via water/soil | CELL bacteria, ORGAN kidney/liver | diseases-infectious.md |
| meningitis | Meningitis | E | some types | ORGAN brain | diseases-infectious.md |
| tooth-infection | Infeksi gigi → abses | C → D | no | ORGAN (tooth), CELL bacteria | diseases-infectious.md |
| uti-kidney | ISK → infeksi ginjal | C → D | no | ORGAN kidney, CELL bacteria | diseases-infectious.md |
| copd | PPOK (paru obstruktif kronis) | D | no | ORGAN lung, CELL (smoke) | diseases-organ-cancer.md |
| asthma | Asma → serangan berat | C → E | no | ORGAN lung (airway cut) | diseases-organ-cancer.md |
| gastritis-ulcer | Maag → tukak lambung → perdarahan | C → D | no | ORGAN stomach | diseases-organ-cancer.md |
| appendicitis | Usus buntu → pecah → peritonitis | E | no | ORGAN intestine | diseases-organ-cancer.md |
| pancreatitis | Pankreatitis akut | E | no | ORGAN pancreas | diseases-organ-cancer.md |
| lung-cancer | Kanker paru | D | no | ORGAN lung, CELL (tumour) | diseases-organ-cancer.md |
| cervical-cancer | Kanker serviks (HPV) | D | the virus is | CELL | diseases-organ-cancer.md |
| breast-cancer | Kanker payudara | D | no | CELL, BODY | diseases-organ-cancer.md |
| colorectal-cancer | Kanker usus besar | D | no | ORGAN intestine, CELL (polyp) | diseases-organ-cancer.md |
| liver-cancer | Kanker hati | D | no | ORGAN liver | diseases-organ-cancer.md |
| anemia | Anemia | C → D | no | CELL (red cells) | diseases-organ-cancer.md |
| dementia | Demensia / Alzheimer | D | no | ORGAN brain, CELL neurons | diseases-organ-cancer.md |
| preeclampsia | Preeklamsia (kehamilan) | E | no | VESSEL, BODY | diseases-organ-cancer.md |
| heatstroke | Heatstroke (sengatan panas) | E | no | BODY, CELL | diseases-organ-cancer.md |
| methanol | Keracunan metanol (miras oplosan) | E | no | CELL (toxin), ORGAN eye/brain | diseases-organ-cancer.md |
| glaucoma | Glaukoma → buta | C → D | no | ORGAN eye | diseases-organ-cancer.md |

Topics the skill does **not** turn into a "how it kills" video without extra care: suicide and self-harm, eating disorders, drug dosing or overdose mechanics, anything framed as a recipe for harm. See `medical-accuracy-and-safety.md`.

## Leading causes of death to anchor topic choice

Global (WHO Global Health Estimates, fact sheet of October 2026, 2023 data): ischaemic heart disease, stroke, COPD, lower respiratory infections, Alzheimer's and other dementias, diabetes, lung cancer, hypertensive heart disease, kidney disease, diarrhoeal diseases. Re-check the live fact sheet before quoting any rank or number.

Indonesia (Kemenkes communications 2023 to 2024): stroke is cited as the leading cause of death (18.5% of deaths, Survei Kesehatan Indonesia 2023 as quoted by Kemenkes, October 2024), followed by ischaemic heart disease; diabetes, TB, COPD, liver cirrhosis and diarrhoea are also in the top group. Figures differ between sources (IHME, SRS, SKI): always name the source and year on screen.
