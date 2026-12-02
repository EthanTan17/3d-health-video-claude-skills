# Visual language for disease videos

The engineering kit draws machines in cut-away. A body is drawn the same way: a **cut face toward the camera** so the viewer sees inside a vessel, an organ or a cell. This file says which scale to use for which link of the chain, how each medical idea becomes motion, and how to lay the frame out. All helpers are in `kit/med_extras.py` on top of the kit's `explainer_kit.py` and `scene_extras.py`.

## 1. Four scale levels = four sets

| Level | What it shows | Helpers | Camera distance (frame height = distance) |
|---|---|---|---|
| **BODY** | where in the body; symptoms; the person as a whole; closing cards | `body_ghost`, `hotspot`, `ORGAN_AT` anchors, overlay `tube`s for limbs | 3.5 to 4.5 (whole body), 1.5 to 2 (head and chest) |
| **ORGAN** | the organ changing: swelling, shrinking, colour, a dead zone, a lump | `organ(kind, ...)`, `sicken`, `rescale`, `beat`, `_wrinkle`, child spheres for zones | 2.4 to 3.5 |
| **VESSEL / TUBE** | flow inside: blood, air, food; walls, plaque, clots, leaks, ulcers | `artery`, `half_tube`, `lumen_lanes`, `rbc_flow`, `plaque`, `clot`, `pileup`, `burst`, `arrow` | 3.0 to 5.0 |
| **CELL** | germs, immune cells, sugar, toxins, DNA damage, cancer cells dividing | `cell`, `virus`, `bacterium`, `particles`, `swarm`, `drift` | 2.5 to 3.5 |

Build each set at its own X offset (BODY at x = 0, VESSEL at x = 40, ORGAN at x = 80, CELL at x = 120) and join them with **hard cuts** (`shot(..., cut=True)`). Never fly the camera between sets: at 30 fps it reads as a glitch and it costs render time. A "zoom in" feeling comes from a push toward the organ on the BODY set (`shot` to a close pose on `AT['heart']`), then a hard cut to the ORGAN set on the next sentence.

Return to the BODY set at least twice: once early (where is it), once late (what the person feels), so the viewer never loses the "this is a human" anchor.

## 2. Colour code (keep it the same in every video of the series)

| Meaning | Material | Colour |
|---|---|---|
| healthy tissue | `M_tissue` | warm pink |
| vessel wall / lining | `M_vessel`, `M_vessel_in` | red / light pink |
| blood cells | `M_rbc` | red, slightly emissive |
| fat, cholesterol, plaque | `M_plaque` | yellow |
| clot | `M_clot` | dark red-brown |
| dead / scarred tissue | `M_dead`, `M_scar` | grey-brown / pale beige |
| virus / bacteria / parasite | `M_virus`, `M_bact`, `M_parasite` | green / purple / orange |
| toxin, acid | `M_toxin` | acid green |
| sugar | `M_sugar` | white cubes |
| danger, inflammation, pain | `M_bad`, `glow(..., color=(1, .1, .06))` | red glow |
| warning | `M_warn` | orange glow |
| protection, healthy, the hope beat | `M_good`, `M_greenplate` | cyan glow / green plate |
| the person | `M_ghost` | translucent blue hologram |

Emission above about 2.5 clips in the Standard view transform (the kit's lesson from video #3): keep `glow` peaks at 2.5 or below and use size and pulse for emphasis.

## 3. Medical idea → motion

| Idea | Motion |
|---|---|
| pressure, force on a wall | `arrow`s pushing on the wall + `pulse` in time with the heartbeat |
| damage / injury of a lining | a flat `M_bad` spot `pop`s on the lining, glow fades in |
| slow build-up over years | `plaque(..., steps=[...])` or `rescale` in steps, each step on a spoken word ("dari tahun ke tahun"), HUD year label optional |
| narrowing | flow lanes squeeze (`lumen_lanes(mound=...)`), `rbc_flow` slower speed and larger gap |
| sudden rupture | a `box` crack in `M_bad` `pop`s on the word, a 0.3 s white `glow` max; never a flash larger than its container |
| clot / blockage | `clot` grows from the crack; flow ends; cells `pileup` upstream |
| lack of oxygen | oxygen dots (`particles` in `M_good`) stop arriving; tissue `sicken`s to dark; a red rim `glow` |
| cell death spreading | a dark zone `rescale`s larger on the word "menit demi menit"; or cells `vanish` one by one |
| infection entering | `virus` / `bacterium` `travel` through a gap, then `swarm` |
| immune fight | white `cell`s (`M_wbc`) `travel` toward microbes; microbes `vanish` (winning) or multiply (losing) |
| inflammation / fever | `glow` pulsing on the organ; BODY ghost tinted warmer |
| leaking vessel | dots `travel` outward through the wall; a fluid `level` rising outside |
| dehydration | a `level_box` + `water_body` inside the BODY torso falling |
| organ swelling / shrinking | `rescale(o, t0, t1, 1.15)` / `rescale(o, t0, t1, 0.8)` |
| heart strain / arrest | `beat` faster with more amplitude; then stop `beat`; HUD `ecg` with `vf_at` and `flat_at` |
| uncontrolled cell division | `swarm(lambda n, p: cell(n, p, r, M_tumor), ...)` with growing spread |
| spread to other organs (metastasis, sepsis) | BODY `hotspot`s lighting up one after another on the words |
| treatment / prevention works | `M_good` shield (`sphere` with low alpha) blocks microbes; flow returns; stage meter marker moves back left |

## 4. Frame layout (1080 x 1920)

```
 0%  ┌──────────────────────┐
     │  safe margin         │
 8%  │  HUD strip: stage    │  stage_meter (sy ≈ 0.13), hud_label values (sy 0.18 - 0.25)
25%  │                      │
     │   SUBJECT            │  keep the subject between 25% and 62% of the height
     │   (body / organ /    │  frame(..., sy=0.42 - 0.50) puts the focus there
62%  │    vessel / cells)   │
67%  │  CAPTIONS            │  captions.py draws at 67 - 70%
70%  │                      │
80%  │  platform buttons    │  nothing important below 80%
100% └──────────────────────┘
```

Check with `project(pose, point)` in mode `none` before any still: print the top and bottom of every set's subject for each pose (the example scene does this).

## 5. HUD vocabulary (screen-fixed, `HUD_` prefix)

- `stage_meter(name, labels, sy=0.13)` + `go(k, t)`: the disease's progression; labels of 9 characters or fewer, 4 to 5 stages.
- `hud_label(name, lines, sx, sy, t0, t1)`: values and names; red plate (`M_redplate`) for danger, green (`M_greenplate`) for the hope beat; only checked numbers.
- `ecg(...)`: heart trace; the flat line is the series' symbol for death. Use it at most once per video.
- `blackout(t0, t1, alpha)`: a dark veil for the worst-case beat; lift it (`t_off`) for the hope beat so the video ends bright.
- Closing card: action line, disclaimer, sources (see `medical-accuracy-and-safety.md`). It stays to the end; `scene_check.py` will report it as STAYS TO THE END, which is fine for this one object only.
- Call `hud_finish()` once before `render_main()`.

## 6. Camera

- One pose per sentence at most; a slow drift inside a sentence (`shot(..., end=push(pose))`).
- Hard cut on every change of set. Inside the VESSEL set, one ease-in toward the tipping point is allowed (`shot(T_crack - 1, ..., closer_pose, mv=0.8)`).
- Organs face the camera; rotate the set, not the camera, if a side view is needed.

## 7. Death beat, approved options

1. HUD `ecg` → `vf_at` → `flat_at`, then `blackout` partly (0.7 to 0.85 alpha), then lift.
2. BODY ghost `sicken`s from blue to grey and its `glow` goes to 0 while the stage meter reaches the last block.
3. The organ's last hotspot goes out (`vanish`) and the organ `sicken`s grey.

Never: a lying body, a coffin, a real face, blood pooling realistically, a flatline with a beep sound added later (no sound design here anyway).

## 8. Preview checklist specific to disease scenes

- Every `organ()` kind used: one still at 540x960, 12 samples (shapes are stylised; check they read as the organ).
- The hologram body: its translucent layers can go black where `M_ghost` shells overlap: if so, raise alpha slightly or move the inner object (kit keyframe rule 4: coplanar and stacked transparency).
- Flow: a 5 to 7 frame motion strip where lanes change (`rbc_flow` phases) and where the clot closes.
- Colour of `sicken` steps at their start and end seconds.
- HUD text readability at 270x480 (if it reads there, it reads on a phone).
