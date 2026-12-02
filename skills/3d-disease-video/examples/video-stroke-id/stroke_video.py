"""stroke_video.py - example disease job: "Stroke berawal dari tensi" (Indonesian, about 64 s).
Chain shown: high blood pressure -> injured artery wall -> cholesterol plaque -> narrowing -> plaque cracks -> clot blocks the artery
-> brain tissue behind it loses oxygen -> one-sided weakness -> permanent damage or death -> warning signs -> prevention.

Three sets side by side, joined by hard cuts (the camera never flies between them):
  BODY   x = 0    hologram person, stage meter, symptoms, closing cards
  VESSEL x = 40   cut-open artery: pressure, plaque, crack, clot, flow that slows and stops
  BRAIN  x = 80   stylised brain: the blocked branch and the zone that dies
Every cue comes from words.json through T(); the draft words.json from draft_words.py is enough for CPU previews,
the real one from asr.py + align.py replaces it before the render and the animation follows.

  python3 stroke_video.py still 270 480 4 st/r1 1.0 6.0 12.0     (needs the kit files and med_extras.py in this folder)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())
_med = next(p for p in (os.path.join(HERE, 'med_extras.py'), os.path.join(os.environ.get('MED_KIT', ''), 'med_extras.py')) if os.path.exists(p))
exec(open(_med, encoding='utf8').read())

# ---------------------------------------------------------------- cues (words must match script.txt exactly; nth for repeats)
T01 = T('S01'); T01_juta = T('S01', 'juta'); T02 = T('S02'); T02_high = T('S02', 'tinggi'); T02_feel = T('S02', 'terasa')
T03 = T('S03'); T03_num = T('S03', 'seratus'); T03_hit = T('S03', 'menghantam')
T04 = T('S04'); T04_hurt = T('S04', 'luka'); T04_chol = T('S04', 'kolesterol'); T04_stick = T('S04', 'menempel')
T05_plak = T('S05', 'plak'); T05_yr = T('S05', 'tahun', 2); T05_thick = T('S05', 'tebal')
T06 = T('S06'); T06_slow = T('S06', 'melambat'); T07 = T('S07'); T07_crack = T('S07', 'retak')
T08_clot = T('S08', 'bekuan'); T08_full = T('S08', 'sepenuhnya'); T08_end = T('S08', end=True)
T09 = T('S09'); T09_o2 = T('S09', 'oksigen'); T10 = T('S10'); T10_min2 = T('S10', 'menit', 2)
T11 = T('S11'); T11_face = T('S11', 'senyum'); T11_weak = T('S11', 'lemah'); T11_speech = T('S11', 'pelo')
T12 = T('S12'); T12_perm = T('S12', 'permanen'); T12_death = T('S12', 'kematian'); T12_end = T('S12', end=True)
T13 = T('S13'); T13_one = T('S13', 'satu'); T14_sign = T('S14', 'tanda'); T14_go = T('S14', 'segera')
T15 = T('S15'); T15_check = T('S15', 'cek'); T16 = T('S16'); T16_prev = T('S16', 'dicegah')
XB, XV, XO = 0.0, 40.0, 80.0

studio_world()
rim_lights((XB, 0, 1.0), dist=5.0, watts=180); rim_lights((XV, 0.3, 1.0), dist=6.0, watts=260); rim_lights((XO, 0, 1.2), dist=5.0, watts=220)

# ================================================================ BODY set
body, AT = body_ghost('person', (XB, 0, 0))
hot_brain = hotspot('brain', AT['brain'], 0.05, T02_high, T03)                    # the danger lives in the vessels, shown first in the head
M_lame = new_mat('lame_limbs', (0.55, 0.55, 0.60), 0.6, emit=0.2, alpha=0.75)
for nm, pts, r in (('arm', [(-0.235, -0.01, 1.40), (-0.29, -0.01, 1.13), (-0.32, -0.04, 0.88)], 0.047),
                   ('leg', [(-0.10, -0.01, 0.90), (-0.11, -0.01, 0.48), (-0.12, -0.01, 0.07)], 0.067)):
    lm = tube('BODY_lame_' + nm, smooth_path(pts, 6), r, M_lame, res=4); pop(lm, T11_weak); vanish(lm, T13)
pulse_lame = hotspot('brain_l', (XB + 0.045, 0, 1.68), 0.04, T11, T13)              # left hemisphere -> person's right side
cuff = tube('BODY_cuff', [(0.262 + 0.075 * math.cos(a * PI / 12), 0.075 * math.sin(a * PI / 12) - 0.005, 1.25) for a in range(25)], 0.018, M_good, res=3)
pop(cuff, T15_check)

# ================================================================ VESSEL set (artery cut open along X)
ZC, RIN = 1.0, 0.55
wall = artery('carotid', XV - 6.0, XV + 6.0, ZC, RIN, 0.15)
lanes = lumen_lanes(XV - 6.0, XV + 6.0, ZC, RIN, n=3)
for j, ln in enumerate(lanes): rbc_flow(f'rbc_a{j}', ln, T03 - 0.2, T06, speed=2.6, gap=0.75)
H_PL = RIN * 0.95                                                                 # final plaque height
pl = plaque('main', XV, ZC, RIN, 1.7, H_PL, 0, 0, steps=[(T04_stick, 0.001), (T04_stick + 0.5, 0.15), (T05_plak, 0.15), (T05_plak + 0.5, 0.40),
                                                        (T05_yr, 0.40), (T05_yr + 0.5, 0.70), (T05_thick, 0.70), (T05_thick + 0.5, 1.0)])
squeezed = lumen_lanes(XV - 6.0, XV + 6.0, ZC, RIN, n=2, mound=(XV, 1.7, H_PL))
for j, ln in enumerate(squeezed): rbc_flow(f'rbc_b{j}', ln, T06, T08_clot + 0.6, speed=1.0, gap=0.8)
top = ZC - RIN * 0.97 + H_PL
clot('main', (XV, RIN * 0.35, top + 0.20), 0.42, T08_clot, T08_full)
pileup('jam', XV - 1.9, ZC + 0.2, RIN * 0.7, T08_clot + 0.5, T08_end, n=12)
for k, x in enumerate((XV - 3.2, XV + 3.2)):                                       # pressure pushing on the wall
    for sg in (-1, 1):
        a = arrow(f'VES_press{k}{sg}', (x, 0.3, ZC + sg * 0.12), (x, 0.3, ZC + sg * RIN * 0.82), r=0.05)
        pop(a, T03_hit); pulse(a, T03_hit + 0.3, T04 - 0.1, period=0.45, amp=0.18, ip='BEZIER'); vanish(a, T04)
injury = sphere('VES_injury', (XV, RIN * 0.45, ZC - RIN * 0.84), 0.30, M_bad, sx=2.4, sy=0.5, sz=0.25, seg=16); pop(injury, T04_hurt); vanish(injury, T05_plak)
particles('VES_ldl', 12, (XV - 2.5, 0.12, ZC - 0.35), (XV + 2.5, 0.40, ZC + 0.25), 0.07, M_plaque, T04_chol, T05_plak + 0.3)
crack = box('VES_crack', XV - 0.45, XV + 0.45, -0.03, -0.015, top - 0.06, top + 0.01, M_bad, origin='center'); pop(crack, T07_crack)
tag('TAG_plak', [('PLAK', 3.2, M_yellow)], (XV + 2.2, -0.2, ZC + 0.95), T05_plak, T06, d=4.2)
tag('TAG_narrow', [('MENYEMPIT', 2.6, M_white)], (XV + 2.4, -0.2, ZC + 0.95), T06, T07, d=4.2)
tag('TAG_clot', [('BEKUAN DARAH', 2.6, M_white)], (XV + 2.4, -0.2, ZC + 0.95), T08_clot, T09, red=True, d=3.4)

# ================================================================ BRAIN set
brain, BP = organ('brain', 'brain', (XO, 0, 1.2), 1.0)
M_zone = new_mat('ischemic_zone', (0.86, 0.42, 0.40), 0.6, emit=0.0)
zone = sphere('ORG_zone', (0.30, -0.40, 0.08), 0.24, M_zone, sy=0.5, seg=20, parent=brain)
b = bsdf_of(M_zone); DARK, PINK = (0.30, 0.28, 0.36, 1), (0.86, 0.42, 0.40, 1)
for t, c in ((0.0, DARK), (T02 - 0.05, DARK), (T02, PINK), (T09_o2, PINK), (T10_min2 + 0.4, DARK)): key_input(b.inputs['Base Color'], t, c)
glow(M_zone, [(0.0, 0.9), (T02 - 0.05, 0.9), (T02, 0.0), (T09_o2, 0.0), (T10, 0.9), (T12_end, 0.9)], color=(1.0, 0.12, 0.06))
key(zone, 'scale', 0.0, (1, 0.5, 1)); key(zone, 'scale', T10, (0.6, 0.3, 0.6)); key(zone, 'scale', T10_min2 + 0.4, (1.25, 0.55, 1.25), ip='SINE', ease='EASE_IN_OUT')
tube('ORG_brain_artery', smooth_path([(-0.10, -0.50, 0.46), (0.12, -0.53, 0.32), (0.28, -0.54, 0.12)], 6), 0.032, M_vessel, parent=brain, res=5)
bclot = sphere('ORG_brain_clot', (0.12, -0.56, 0.32), 0.06, M_clot, seg=12, parent=brain); pop(bclot, T09)
tag('TAG_o2', [('KURANG OKSIGEN', 2.4, M_white)], (XO - 0.3, -0.6, 2.05), T09_o2, T10_min2, red=True, d=3.0)

# ================================================================ HUD (top strip 8-25 %, captions at 67-70 %, bottom 20 % reserved)
go = stage_meter('stage', ['NORMAL', 'TENSI', 'PLAK', 'SUMBAT', 'STROKE'], sy=0.13, t0=T02, t1=T13 - 0.1)
go(1, T02_high); go(2, T05_plak); go(3, T08_full); go(4, T10)
hud_label('neurons', [('1,9 JUTA', 0.040, M_yellow), ('SEL OTAK / MENIT', 0.018, M_white)], 0.5, 0.20, T01_juta, T02 - 0.05)
hud_label('silent', [('TANPA GEJALA', 0.024, M_white)], 0.5, 0.235, T02_feel, T03 - 0.05)
hud_label('bp', [('140/90 mmHg', 0.030, M_yellow), ('ATAU LEBIH', 0.016, M_white)], 0.5, 0.235, T03_num, T04 - 0.05, plate=M_redplate)
for k, (w, tw) in enumerate((('SENYUM MIRING', T11_face), ('LEMAH SEBELAH', T11_weak), ('BICARA PELO', T11_speech))):
    hud_label(f'sym{k}', [(w, 0.022, M_white)], 0.5, 0.21 + 0.045 * k, tw, T12 - 0.05, plate=M_redplate)
hud_label('perm', [('KERUSAKAN PERMANEN', 0.024, M_white)], 0.5, 0.22, T12_perm, T13 - 0.1, plate=M_redplate)
blackout(T12_death - 0.3, T12_end, alpha=0.8, t_off=T13 - 0.35)
hud_label('no1', [('PENYEBAB KEMATIAN', 0.020, M_white), ('NO. 1', 0.050, M_yellow), ('DI INDONESIA', 0.020, M_white)], 0.5, 0.20, T13_one, T14_sign - 0.05)
hud_label('src1', [('Sumber: Kemenkes RI, SKI 2023', 0.011, M_white)], 0.5, 0.300, T13_one, T14_sign - 0.05)
hud_label('segera', [('SeGeRa Ke RS', 0.030, M_yellow), ('Senyum miring', 0.016, M_white), ('Gerak lemah sebelah', 0.016, M_white), ('bicaRa pelo', 0.016, M_white),
                     ('Kebas sebelah', 0.016, M_white), ('Rabun mendadak', 0.016, M_white), ('Sakit kepala hebat', 0.016, M_white)], 0.5, 0.30, T14_sign, T15 - 0.05)
hud_label('check', [('CEK TEKANAN DARAH', 0.024, M_white), ('SECARA RUTIN', 0.018, M_white)], 0.5, 0.20, T15_check, T16 - 0.05, plate=M_greenplate)
hud_label('prevent', [('9 DARI 10', 0.046, M_yellow), ('STROKE BISA DICEGAH', 0.020, M_white)], 0.5, 0.19, T16_prev)
hud_label('disc', [('Edukasi umum, bukan pengganti dokter.', 0.011, M_white), ('Sumber: Kemenkes RI, WHO', 0.011, M_white)], 0.5, 0.295, T16_prev + 0.2)
hud_finish()

# ================================================================ camera: hard cuts between sets, slow drifts inside a set
P_BRAIN = frame(90, 8, 3.1, (XO, 0, 1.25), sy=0.50); P_BRAIN_IN = frame(88, 6, 2.4, (XO + 0.25, 0, 1.30), sy=0.50)
P_BODY = frame(90, 4, 4.0, (XB, 0, 0.95), sy=0.42); P_HEAD = frame(90, 3, 1.7, (XB, 0, 1.45), sy=0.45)
P_VES = frame(90, 3, 4.8, (XV, 0.3, 1.0), sy=0.45); P_VES_IN = frame(90, 3, 3.4, (XV, 0.3, 0.95), sy=0.45)
shot(0.0, T02, P_BRAIN_IN, end=push(P_BRAIN_IN, 0.05), cut=True)
shot(T02, T03, P_BODY, end=P_HEAD, cut=True)
shot(T03, T07, P_VES, cut=True)
shot(T07, T09, P_VES_IN, mv=0.8)
shot(T09, T11, P_BRAIN, end=P_BRAIN_IN, cut=True)
shot(T11, T13, P_BODY, cut=True)
shot(T13, DUR, P_BODY, end=push(P_BODY, 0.03), cut=True)
if MODE == 'none':
    for nm, pose_, p in (('body head', P_BODY, (XB, 0, 1.75)), ('body feet', P_BODY, (XB, 0, 0.0)), ('artery top', P_VES, (XV, 0, ZC + RIN + 0.15)),
                         ('artery floor', P_VES, (XV, 0, ZC - RIN - 0.15)), ('brain top', P_BRAIN, (XO, 0, 1.75)), ('vessel close floor', P_VES_IN, (XV, 0, ZC - RIN - 0.15)), ('head close chin', P_HEAD, (XB, 0, 1.50))):
        print(nm, 'on screen (x, y):', project(pose_, p))
render_main()
