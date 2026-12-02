"""med_gallery.py (med kit v0.1) - one still per medical helper, to see the look before writing a real scene. Free, CPU only.

    bash ~/kit/newjob.sh ~/jobs/gallery && cp ~/kit/demo/{job.env,words.json,script.txt,keywords.txt} ~/jobs/gallery/
    cp <skill dir>/kit/med_extras.py <skill dir>/kit/med_gallery.py ~/jobs/gallery/ && cd ~/jobs/gallery
    python3 med_gallery.py still 270 480 6 st/gal 0.4 1.2 2.0 2.8 3.6 4.4 5.2 6.0 6.8 7.6

Each 0.8 s window shows one set (hard cuts): body + hotspot, heart, brain, lungs, kidneys + liver, artery with plaque/clot/flow,
microbes, cells + particles, stomach/pancreas/eye, HUD (stage meter, ECG, labels). Uses the kit demo words.json (8 s).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'med_extras.py'), encoding='utf8').read())

studio_world(); W = 0.8                                                       # seconds per set
def win(i): return i * W
def at(i, focus, d=3.2, el=6): shot(win(i), win(i + 1), frame(90, el, d, focus, sy=0.48), cut=True)

body, AT = body_ghost('demo', (0, 0, 0)); hotspot('heart', AT['heart'], 0.05, 0.0); hotspot('liver', AT['liver'], 0.05, 0.0, m=M_warn)
at(0, (0, 0, 0.95), d=4.0); rim_lights((0, 0, 1.0), 5.0, 180)
X = 12
heart, HP = organ('heart', 'demo', (X, 0, 1.2)); beat(heart, 0.0, DUR, bpm=90); at(1, (X, 0, 1.3), d=3.0); rim_lights((X, 0, 1.2), 5.0, 220)
brain, BP = organ('brain', 'demo', (2 * X, 0, 1.2)); at(2, (2 * X, 0, 1.2), d=3.0); rim_lights((2 * X, 0, 1.2), 5.0, 220)
M_smoker = new_mat('smoker_lung', (0.86, 0.42, 0.40), 0.6); lung, LP = organ('lung', 'demo', (3 * X, 0, 1.2), m=M_smoker); sicken(M_smoker, win(3), win(4), (0.35, 0.30, 0.30))
at(3, (3 * X, 0, 1.3), d=3.2); rim_lights((3 * X, 0, 1.2), 5.0, 220)
organ('kidney', 'demo', (4 * X - 0.9, 0, 1.2), 0.8); M_fatty = new_mat('fatty_liver', (0.86, 0.42, 0.40), 0.55)
liv, LV = organ('liver', 'demo', (4 * X + 0.8, 0, 1.2), 0.8, m=M_fatty); sicken(M_fatty, win(4), win(5), (0.92, 0.78, 0.45))
at(4, (4 * X, 0, 1.2), d=3.6); rim_lights((4 * X, 0, 1.2), 5.0, 220)
XV = 5 * X; artery('demo', XV - 5, XV + 5, 1.0, 0.55, 0.15); plaque('demo', XV, 1.0, 0.55, 1.6, 0.5, win(5), win(5) + 0.4)
clot('demo', (XV, 0.2, 1.0 - 0.53 + 0.5 + 0.18), 0.38, win(5) + 0.4, win(6) - 0.1)
for j, ln in enumerate(lumen_lanes(XV - 5, XV + 5, 1.0, 0.55, n=2, mound=(XV, 1.6, 0.5))): rbc_flow(f'demo{j}', ln, 0.0, DUR, speed=1.2)
pileup('demo', XV - 1.8, 1.15, 0.38, win(5) + 0.2, win(6)); at(5, (XV, 0.3, 1.0), d=4.6, el=3); rim_lights((XV, 0.3, 1.0), 6.0, 260)
XM = 6 * X; swarm(lambda n, p: virus(n, p, 0.22), 'v', (XM - 0.6, 0, 1.3), 6, 0.7, win(6), win(7) - 0.1)
for k in range(5): bacterium(f'b{k}', (XM + 0.5 + 0.2 * k, -0.1 * k, 0.8 + 0.25 * k), angle=0.5 * k)
at(6, (XM, 0, 1.1), d=3.2); rim_lights((XM, 0, 1.1), 5.0, 220)
XC = 7 * X; [cell(f'c{k}', (XC - 0.8 + 0.8 * k, 0.1, 1.2), 0.32) for k in range(3)]
particles('CELL_sugar', 20, (XC - 1.2, -0.2, 0.5), (XC + 1.2, 0.2, 0.8), 0.05, M_sugar, win(7), shape='cube')
at(7, (XC, 0, 1.0), d=3.2); rim_lights((XC, 0, 1.0), 5.0, 220)
XS = 8 * X; organ('stomach', 'demo', (XS - 0.8, 0, 1.3), 0.7); organ('pancreas', 'demo', (XS + 0.2, 0, 0.6), 0.7); organ('eye', 'demo', (XS + 0.8, 0, 1.6), 0.5)
at(8, (XS, 0, 1.1), d=3.4); rim_lights((XS, 0, 1.1), 5.0, 220)
XH = 9 * X; body_ghost('hud', (XH, 0, 0)); at(9, (XH, 0, 0.95), d=4.0)
go = stage_meter('demo', ['NORMAL', 'TAHAP 1', 'TAHAP 2', 'TAHAP 3', 'KRITIS'], t0=win(9)); go(3, win(9) + 0.1)
ecg('demo', 0.5, 0.25, 0.8, 0.05, win(9) - 2.0, win(9) + 0.7, bpm=80, vf_at=win(9) + 0.1, flat_at=win(9) + 0.45)
hud_label('demo', [('GAGAL GINJAL', 0.030, M_white), ('TAHAP AKHIR', 0.018, M_white)], 0.5, 0.31, win(9), plate=M_redplate)
hud_finish(); render_main()
