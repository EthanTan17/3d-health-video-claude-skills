# Catalog: infections

Same schema as `diseases-cardiometabolic.md`. For infections the chain usually has four acts: **entry** (how the germ gets in), **multiplication** (where it settles), **damage** (what the germ or the body's own reaction does), **collapse** (dehydration, shock, organ failure). The body's defence is a character too: show it fighting, then losing, then (in the hope beat) winning with vaccines, treatment or prevention.

Infectious topics have the strongest platform rules (prevention, transmission and treatment claims must match WHO / Kemenkes): see `medical-accuracy-and-safety.md`. Never show a real ethnic group, place of worship or neighbourhood as "the source" of an outbreak.

---

### dengue
**Demam berdarah dengue (DBD).** Endemic in Indonesia; peaks in the rainy season.
- **Cause:** dengue virus (4 serotypes) transmitted by the *Aedes aegypti* (and *Ae. albopictus*) mosquito, which breeds in clean standing water around homes and bites mostly in the daytime.
- **Chain:** infected mosquito bites → virus multiplies in the blood → high fever 2 to 7 days → platelets fall → around the time the fever drops (the "critical phase", often days 3 to 7) the capillaries can start to leak plasma → blood thickens, blood pressure falls → shock (dengue shock syndrome) and bleeding.
- **Stages:** DEMAM · TROMBOSIT TURUN · FASE KRITIS · BOCOR PLASMA · SYOK.
- **Kills by:** shock from plasma leakage, severe bleeding, organ damage. A second infection with a different serotype raises the risk of severe dengue.
- **Red flags (warning signs):** severe belly pain, persistent vomiting, bleeding gums or nose, black stool, restlessness or drowsiness, cold clammy skin, little urine, especially when the fever goes down. "Fever dropping does not mean recovery."
- **Prevention:** Kemenkes **3M Plus** (menguras, menutup, mendaur ulang/memanfaatkan barang bekas + mencegah gigitan, dll.); dengue vaccine where recommended (check current Kemenkes / IDAI status).
- **Visual:** CELL `virus` in blood; VESSEL thin capillary as a small `artery` whose wall gets "pores" (small `M_bad` spots) and blue-ish fluid dots leaving through the wall (`particles` travelling outward with `travel`); platelets as small flat discs decreasing in number (vanish staggered); HUD counter of platelets only with checked values.
- **Verify:** WHO "Dengue and severe dengue"; Kemenkes P2P dengue pages and the current case numbers; IDAI for children.
- **Careful:** no claims that guava juice or any food raises platelets to cure dengue; say "minum cukup, segera periksa".

### typhoid
**Demam tifoid (tifus).**
- **Cause:** *Salmonella* Typhi, through food or water contaminated with faeces.
- **Chain:** bacteria swallowed → they cross the gut wall → spread through lymph and blood → fever rising step by step, weakness, belly pain → in the second to third week the gut wall (Peyer's patches) can ulcerate → bleeding or a hole (perforation) → the gut contents leak into the belly (peritonitis).
- **Kills by:** gut perforation with peritonitis and sepsis, severe bleeding.
- **Red flags:** sudden severe belly pain, rigid belly, black or bloody stool, confusion.
- **Prevention:** safe water, handwashing with soap, cooked food, typhoid vaccine; full antibiotic course when prescribed (resistance is rising).
- **Visual:** ORGAN intestine as a `half_tube` gut with `bacterium` swarm on the wall, ulcer spot `glow`, then a hole and `particles` escaping.
- **Verify:** WHO "Typhoid" fact sheet; Kemenkes.

### diarrhoea
**Diare → dehidrasi.** Dangerous above all for young children and older people.
- **Cause:** viruses (rotavirus, norovirus), bacteria, parasites from contaminated water, food or hands.
- **Chain:** germ in the gut → gut cells pour out water and salts or absorb too little → many watery stools → the body loses water and salts faster than it takes them in → blood volume falls, blood thickens → kidneys and brain get too little → shock.
- **Kills by:** dehydration and shock, salt imbalance.
- **Red flags:** very thirsty or unable to drink, sunken eyes, no urine for hours, very sleepy or floppy child, blood in stool.
- **What to do (authority guidance):** ORS (oralit) and zinc for children per WHO/UNICEF and Kemenkes "LINTAS Diare"; keep breastfeeding; go to a health facility with danger signs.
- **Prevention:** clean water, handwashing with soap, rotavirus vaccine (national programme), breastfeeding.
- **Visual:** CELL gut lining cells with water dots (`particles` in `water_material`) flowing out; BODY with a "water level" inside the torso dropping (`level_box` + `water_body`) - a strong, non-gory picture of dehydration.
- **Verify:** WHO "Diarrhoeal disease" fact sheet; Kemenkes LINTAS Diare; IDAI.

### pneumonia
**Pneumonia (radang paru).** A top killer of young children and older people.
- **Cause:** bacteria (e.g. pneumococcus), viruses (influenza, RSV, SARS-CoV-2), others.
- **Chain:** germs reach the air sacs (alveoli) → immune cells rush in and the sacs fill with fluid and pus → less surface for oxygen → oxygen in the blood falls (fast breathing, chest drawing in) → the germ or the inflammation can spread into the blood (sepsis).
- **Kills by:** respiratory failure (too little oxygen), sepsis.
- **Red flags:** fast or difficult breathing, chest indrawing in children, bluish lips, confusion, high fever with breathlessness.
- **Prevention:** vaccines (PCV, Hib, measles, influenza where available), clean air (no indoor smoke, no smoking), good nutrition, handwashing.
- **Visual:** ORGAN lung; CELL alveoli as clusters of small spheres (`cell` with light membrane) filling with liquid (`sicken` toward yellow and a rising `level_box`); oxygen dots (`particles` in `M_good`) passing less and less.
- **Verify:** WHO "Pneumonia" fact sheet; UNICEF; IDAI.

### tuberculosis
**Tuberkulosis (TBC).** Indonesia is among the countries with the highest TB burden.
- **Cause:** *Mycobacterium tuberculosis*, spread through the air when a person with active lung TB coughs or talks.
- **Chain:** bacteria are inhaled → immune cells wall them off (latent TB, no symptoms, not contagious) → when immunity weakens (HIV, diabetes, malnutrition, smoking) they wake up → they destroy lung tissue and form cavities → cough over 2 weeks, fever, night sweats, weight loss → coughing spreads it to others → without full treatment it can spread to other organs.
- **Kills by:** progressive lung destruction, massive coughing of blood, spread to brain (TB meningitis), and in people with HIV.
- **Red flags:** cough two weeks or more, coughing blood, night sweats, weight loss, fever.
- **Prevention / treatment message:** TB is curable with a full course of medicine (usually 6 months for drug-sensitive TB) that is free at puskesmas in Indonesia; stopping early leads to drug-resistant TB. BCG vaccine for infants. Ventilation, cough etiquette.
- **Visual:** CELL `bacterium` (slender rods) inside a ring of immune `cell`s (walled-off granuloma), ring breaks (`vanish` staggered), lung area `sicken` and a cavity (`sphere` in dark `M_tissue_in` growing); BODY person coughing particles toward another person (silhouettes only).
- **Verify:** WHO "Global Tuberculosis Report" (latest year); Kemenkes TBC programme (tbindonesia.or.id).
- **Careful:** no stigma (TB is not a curse or a sign of poverty or uncleanliness); stress that treatment is free and works.

### hiv
**HIV → AIDS.**
- **Cause:** HIV, through blood (shared needles, unsafe transfusion), unprotected sex, and mother to child during pregnancy, birth or breastfeeding. Not through touching, hugging, sharing food, mosquitoes.
- **Chain:** virus enters the blood → it infects CD4 immune cells and uses them to copy itself → CD4 cells die over years, often with no symptoms → immunity collapses (AIDS) → infections a healthy body would handle (TB, pneumonia, fungal infections) and some cancers take over.
- **Kills by:** opportunistic infections (TB is the most common cause of death in people with HIV), cancers.
- **Hope beat (essential):** with antiretroviral therapy (ARV) taken every day, the virus can be suppressed; people can live long lives, and undetectable = untransmittable (U=U). Testing and ARV are available at puskesmas / hospitals in Indonesia.
- **Visual:** CELL CD4 cells (`cell` with blue `M_good` membrane) getting virus (`virus`) docked, then fading (`sicken`, `vanish` staggered); counter of CD4 cells as an abstract bar, not numbers unless checked.
- **Verify:** WHO "HIV and AIDS" fact sheet; UNAIDS; Kemenkes.
- **Careful:** strongly stigma-prone: no moral framing, no implying who "deserves" it, person-first language ("orang dengan HIV", ODHIV).

### hepatitis-b
**Hepatitis B → sirosis → kanker hati.**
- **Cause:** hepatitis B virus via blood, sex, and mother to baby at birth (the most common route in high-prevalence areas).
- **Chain:** virus infects liver cells → the immune system attacks infected cells → most adults clear it, but infection at birth usually becomes chronic → years of silent inflammation → scarring (fibrosis) → cirrhosis → liver failure or liver cancer.
- **Kills by:** cirrhosis complications, liver cancer.
- **Prevention:** hepatitis B vaccine, including the birth dose; screening pregnant women; antiviral treatment for chronic infection.
- **Visual:** ORGAN liver; CELL `virus` on liver `cell`s; liver colour `sicken` and `_wrinkle` toward cirrhosis; a `M_tumor` lump growing.
- **Verify:** WHO "Hepatitis B" fact sheet; Kemenkes.

### malaria
**Malaria.** Mostly eastern Indonesia (Papua and others); check current endemic areas.
- **Cause:** *Plasmodium* parasites (falciparum is the most dangerous), transmitted by *Anopheles* mosquitoes biting mostly at night.
- **Chain:** bite → parasites go to the liver and multiply → they burst out and invade red blood cells → cycles of fever and chills as red cells burst → anaemia → in falciparum malaria infected red cells stick to small vessel walls (including the brain) → blocked flow.
- **Kills by:** cerebral malaria (coma), severe anaemia, kidney failure, breathing failure; children and pregnant women are most at risk.
- **Red flags:** fever after being in an endemic area, confusion, convulsions, dark urine, breathlessness.
- **Prevention:** bed nets, repellent, testing every fever in endemic areas, full treatment.
- **Visual:** CELL red cell discs (`rbc_flow`) with a small `M_parasite` inside, bursting (`burst` with tiny drops); VESSEL small vessel where infected cells stick (`pileup`).
- **Verify:** WHO "World Malaria Report" / fact sheet; Kemenkes malaria programme.

### sepsis
**Sepsis.** Emergency; can follow any infection.
- **Chain:** an infection (lung, urine, gut, skin, wound) → the body's response goes out of control and starts harming its own tissues → vessels widen and leak → blood pressure drops → organs get too little blood (kidneys, brain, lungs) → septic shock → multiple organ failure.
- **Kills by:** septic shock and organ failure.
- **Red flags:** a person with an infection who becomes confused, breathes very fast, has very fast heart rate, cold mottled skin, little urine, or "feels like they might die".
- **Prevention:** vaccines, hygiene, early treatment of infections, early recognition: "Could it be sepsis?".
- **Visual:** BODY with multiple hotspots lighting up one after another (lungs, kidneys, brain) and the ghost `M_ghost` fading; VESSEL leaking.
- **Verify:** WHO "Sepsis" fact sheet; Surviving Sepsis Campaign.

### tetanus
**Tetanus.**
- **Cause:** *Clostridium tetani* spores from soil, dust, animal dung entering through a wound (nail, deep puncture, dirty cut, burns), or the umbilical stump in newborns.
- **Chain:** spores in a deep wound with little oxygen → bacteria grow and release a toxin → the toxin travels along nerves to the spinal cord → it blocks the nerve signals that relax muscles → muscles lock: jaw (lockjaw), neck, back, painful spasms → breathing muscles spasm.
- **Kills by:** spasm of breathing muscles and throat, unstable heart and blood pressure.
- **Prevention:** tetanus vaccination (and boosters), wound cleaning and medical care for dirty or deep wounds.
- **Visual:** CELL toxin (`particles` in `M_toxin`) travelling along a nerve (`tube` in `M_nerve`, `travel`), muscles as bundles of `tube`s that stay contracted (`rescale` shorter, `glow` red).
- **Verify:** WHO "Tetanus" fact sheet.

### rabies
**Rabies.** Almost always fatal once symptoms start; fully preventable before that.
- **Cause:** rabies virus in saliva of infected animals (in Indonesia mostly dogs, also cats, monkeys) through bites or scratches.
- **Chain:** bite → virus stays near the wound for days to months → it climbs along nerves toward the brain → in the brain it causes inflammation → fear of water, agitation, paralysis → coma.
- **Kills by:** brain inflammation (encephalitis). Once symptoms appear, death is near-certain.
- **What to do (authority guidance):** wash the wound with soap and running water for about 15 minutes, then go to a health facility immediately for post-exposure prophylaxis (vaccine and, when needed, immunoglobulin). Vaccinate dogs.
- **Visual:** CELL `virus` travelling along a `M_nerve` tube from hand to brain (`travel`), with a timer-like HUD bar showing the window to act (no numbers unless checked).
- **Verify:** WHO "Rabies" fact sheet; Kemenkes rabies pages.
- **Careful:** the message is urgency and prevention, not hopelessness: wash + go immediately.

### leptospirosis
**Leptospirosis.** Rises after floods.
- **Cause:** *Leptospira* bacteria in urine of rats and other animals, entering through cuts or mucous membranes from flood water or wet soil.
- **Chain:** bacteria enter skin or eyes → spread in blood → fever, muscle pain (calves), red eyes → in severe cases (Weil's disease) kidney failure, jaundice, bleeding in lungs.
- **Kills by:** kidney failure, lung haemorrhage, liver failure.
- **Prevention:** boots and gloves in flood water, cover wounds, rat control; see a doctor for fever after flood exposure.
- **Visual:** CELL spiral bacteria (a `tube` along a helix, like the engine example's spring helper) entering a skin cut; ORGAN kidney `sicken`.
- **Verify:** WHO; Kemenkes.

### meningitis
**Meningitis.**
- **Cause:** bacteria (meningococcus, pneumococcus, Hib), viruses, TB, fungi.
- **Chain:** germs reach the membranes around brain and spinal cord → inflammation and swelling → pressure inside the skull → reduced blood flow to brain; with meningococcus, bloodstream infection and a purple non-blanching rash.
- **Kills by:** brain swelling, sepsis; survivors can have hearing loss or brain damage.
- **Red flags:** fever with stiff neck, severe headache, light hurting eyes, confusion, a rash that does not fade under a glass, bulging soft spot in babies.
- **Prevention:** vaccines (Hib, pneumococcal, meningococcal where recommended).
- **Visual:** ORGAN brain with a translucent membrane shell (`sphere` slightly larger, `M_ghost`-like) glowing and swelling (`rescale`).
- **Verify:** WHO "Meningitis" fact sheet.

### tooth-infection
**Infeksi gigi → abses.** Viral "sakit gigi bisa mematikan" topic: keep it proportionate.
- **Chain:** cavity reaches the pulp → bacteria infect the tooth root → pus collects (abscess) → swelling of face or jaw → rarely, spread into deep neck spaces or the blood (Ludwig's angina, sepsis) which can block the airway.
- **Kills by:** rarely, airway obstruction from deep neck infection, or sepsis.
- **Red flags:** swelling under the jaw or neck, trouble swallowing or breathing, fever, unable to open mouth: emergency.
- **Prevention:** brush with fluoride toothpaste, limit sugar, regular dental checks, treat cavities early.
- **Visual:** ORGAN tooth (build from `cyl` + `sphere` in `M_bone`) cut in section, `bacterium` swarm moving down the canal, abscess `sphere` growing in `M_warn`.
- **Verify:** NHS dental abscess; WHO oral health.
- **Careful:** emphasise that serious spread is uncommon, so the video informs without causing panic.

### uti-kidney
**Infeksi saluran kemih → infeksi ginjal.**
- **Chain:** bacteria (usually *E. coli*) enter the urethra → bladder infection (burning, frequent urination) → untreated, they climb the ureters to the kidneys (pyelonephritis: fever, flank pain) → they can enter the blood (urosepsis).
- **Kills by:** urosepsis, especially in older people, pregnancy, diabetes, blockage (stones).
- **Red flags:** fever, back or flank pain, vomiting, confusion in older adults.
- **Prevention:** drink enough, do not hold urine for long, hygiene; finish prescribed antibiotics.
- **Visual:** ORGAN kidney + bladder (`sphere`) connected by ureter tubes; `bacterium` swarm climbing (`travel`); kidney `glow`.
- **Verify:** NHS; EAU guidelines; IAUI.
