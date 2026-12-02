"""dbd_v3.py - "Tagihan 28 juta karena DBD", flat vector stickman look (v3: no lamps, outlines, long lens, letterbox) (35 s, Indonesian, told by the family: "kami").
Look borrowed as format only (from a reference short the user chose): white stick figures in side view, one muted colour per
scene with a single red accent, glossy floor reflections, framed split panels, dips through black instead of hard cuts,
typewriter captions at the top (captions.py style "typewriter"). Story, sets and sentences are our own.

Sets (x offsets), joined by dips to black:
  CASH  x = 0    hospital cashier at night (navy): the bill (S01), father on the bench, piggy bank breaks (S08)
  HOME  x = 30   house by day (warm brown): child plays by the water tub, the mosquito bites (S02)
  PANEL x = 60   split screen: KAMAR (child in bed) over DARAH (blood vessel): virus, platelets (S03, S04), plasma leak (S06)
  WAKE  x = 80   bedroom morning: fever gone, child sits up, then red light: critical phase (S05)
  ICU   x = 100  intensive care (cold blue-grey): monitor, IV, parents (S07)
  BATH  x = 130  bathroom by day: drain and close the tub (S09), closing card
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'med_extras.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'story_extras.py'), encoding='utf8').read())

# ---------------------------------------------------------------- cues
T01 = T('S01'); T01_juta = T('S01', 'juta'); T01_bill = T('S01', 'tagihan'); T01_rs = T('S01', 'sakit')
T02 = T('S02'); T02_bite = T('S02', 'gigitan'); T02_day = T('S02', 'siang')
T03 = T('S03'); T03_blood = T('S03', 'darah'); T03_fever = T('S03', 'demam')
T04 = T('S04'); T04_down = T('S04', 'turun')
T05 = T('S05'); T05_calm = T('S05', 'reda'); T05_ok = T('S05', 'sembuh'); T05_but = T('S05', 'ternyata'); T05_crit = T('S05', 'kritis')
T06 = T('S06'); T06_leak = T('S06', 'bocor'); T06_seep = T('S06', 'merembes')
T07 = T('S07'); T07_drop = T('S07', 'anjlok'); T07_shock = T('S07', 'syok'); T07_life = T('S07', 'nyawa'); T07_icu = T('S07', 'intensif')
T08 = T('S08'); T08_safe = T('S08', 'selamat'); T08_save = T('S08', 'tabungan'); T08_gone = T('S08', 'habis')
T09 = T('S09'); T09_drain = T('S09', 'menguras'); T09_close = T('S09', 'menutup'); T09_check = T('S09', 'periksa'); T09_end = T('S09', end=True)
XC, XH, XP, XW, XI, XB = 0.0, 30.0, 60.0, 80.0, 100.0, 130.0

studio_world(top=(0.02, 0.02, 0.03), bottom=(0.0, 0.0, 0.0), floor=(0.0, 0.0, 0.0), sun_energy=0.25)
RED = (0.86, 0.08, 0.07)
M_red = flat_mat('accent_red', RED, emit=0.9)
M_paper = flat_mat('paper', (0.95, 0.94, 0.90), emit=0.25)
M_inkd = flat_mat('ink', (0.12, 0.12, 0.14))
M_wood = flat_mat('wood_dark', (0.30, 0.20, 0.13))
def lamp(name, at, target, color, watts, size=2.0): return area('LGT_' + name, at, target, size, watts, color)

# ================================================================ CASH: hospital cashier at night
story_floor('cash_floor', XC - 9, XC + 9, (0.05, 0.06, 0.09), y0=-18.0)
backdrop('cash_wall', XC - 9, XC + 9, 4.5, (0.06, 0.08, 0.13))
win = box('CASH_window', XC + 1.45, XC + 2.35, 1.55, 1.58, 1.15, 1.75, flat_mat('cash_glass', (0.95, 0.78, 0.48), emit=0.55))
box('CASH_counter', XC + 1.15, XC + 2.45, 1.0, 1.55, 0.0, 0.95, flat_mat('counter', (0.16, 0.19, 0.28)))
sg = text('CASH_sign', 'KASIR', (XC + 1.9, 1.5, 1.98), 0.16, flat_mat('sign_txt', (0.85, 0.88, 0.95), emit=0.8))
box('CASH_bench', XC - 1.6, XC - 0.4, 0.2, 0.6, 0.40, 0.47, M_wood); box('CASH_bench_leg', XC - 1.55, XC - 0.45, 0.35, 0.45, 0.0, 0.40, M_wood)
halo('cash_lamp', (XC + 0.2, 1.4, 2.7), 0.9, (0.85, 0.90, 1.0), 0.7)
for k, dx in enumerate((-2.6, -1.3)): door(f'cash_door{k}', XC + dx, 1.58, color=(0.20, 0.22, 0.30), frame=(0.08, 0.09, 0.13), label=('POLI ANAK' if k else 'IGD'))
box('CASH_stripe', XC - 9, XC + 9, 1.57, 1.58, 0.9, 0.95, flat_mat('cash_stripe', (0.16, 0.19, 0.28)))
lamp('cash_key', (XC - 1.5, -4.0, 3.0), (XC + 0.5, 0, 1.0), (0.80, 0.86, 1.0), 140); lamp('cash_warm', (XC + 2.5, -1.0, 1.6), (XC + 0.8, 0, 1.0), (1.0, 0.8, 0.55), 90, 1.0)

dad = stickman('dad', (XC - 0.15, 0, 0), 1.72, face=1)
mom = stickman('mom', (XC + 1.15, 0, 0), 1.60, face=-1)
kid = stickman('kid', (XC + 1.55, 0, 0), 1.10, face=-1)
pose(dad, 0.0, 'hold', dur=0); hold(dad, T01_bill); pose(dad, T01_bill + 0.5, dict(torso=-8, neck=-12, armN=60, elbN=50, armF=55, elbF=55))   # leans back
pose(mom, T01_bill + 0.1, 'stand', dur=0); pose(mom, T01_bill + 0.45, 'shock')
bill_root = empty('BILL_root', (XC + 0.42, -0.12, 1.22))
paper = box('BILL_paper', -0.46, 0.46, -0.005, 0.005, -1.05, 0.0, M_paper, origin='top', parent=bill_root)
key(paper, 'scale', 0.0, (1, 1, 0.08)); key(paper, 'scale', T01 + 0.1, (1, 1, 0.08), ip='SINE', ease='EASE_OUT'); key(paper, 'scale', T01_juta, (1, 1, 1.0))
for k in range(6):
    ln = box(f'BILL_line{k}', -0.26, 0.10 + 0.08 * (k % 2), -0.012, -0.008, -0.14 - 0.11 * k, -0.125 - 0.11 * k, M_inkd, origin='center', parent=bill_root)
    show(ln, T01 + 0.15 + (T01_juta - T01) * (k + 1) / 7)
tot = text('BILL_total', 'Rp 28.000.000', (0.0, -0.02, -0.92), 0.13, M_red, parent=bill_root); pop(tot, T01_juta + 0.05)
text('BILL_totlab', 'TOTAL', (-0.18, -0.02, -0.80), 0.05, M_inkd, parent=bill_root)
# S08: the same corner later: father on the bench, the bill on the floor, the piggy bank breaks
stand_at(dad, T08 - 0.05, (XC - 1.15, 0, -0.39)); pose(dad, T08 - 0.05, 'sad_sit', dur=0)
stand_at(mom, T08 - 0.05, (XC - 0.15, 0, 0)); pose(mom, T08 - 0.05, 'hug', dur=0)
stand_at(kid, T08 - 0.05, (XC + 0.12, 0, 0)); pose(kid, T08 - 0.05, 'stand', dur=0)
key(bill_root, 'location', T08 - 0.06, (XC + 0.42, -0.12, 1.22), ip='CONSTANT'); key(bill_root, 'location', T08 - 0.05, (XC - 0.55, -0.3, 0.02), ip='CONSTANT')
key(bill_root, 'rotation_euler', T08 - 0.06, (0, 0, 0), ip='CONSTANT'); key(bill_root, 'rotation_euler', T08 - 0.05, (math.radians(-90), 0, math.radians(15)), ip='CONSTANT')

def half_shell(name, r, side, m, sx=1.0, sy=1.0, sz=1.0, parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x * side < -1e-4], context='VERTS')
    for v in bm.verts: v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, parent)
M_pig = flat_mat('piggy', (0.95, 0.52, 0.62), 0.5, emit=0.2)
pig = empty('PIG_root', (XC - 0.62, -0.05, 0.62)); pig.scale = (0.35, 0.35, 0.35); halves = []
for side in (-1, 1):
    hg = empty(f'PIG_hinge{side}', (0, 0, -0.34), parent=pig)
    half_shell(f'PIG_half{side}', 0.38, side, M_pig, sx=1.25, sy=0.95, sz=0.9, parent=hg).location = (0, 0, 0.34); halves.append(hg)
cyl('PIG_snout', (0.46, 0, 0.32), 0.12, 0.12, M_pig, seg=16, parent=halves[1]).rotation_euler = (0, math.radians(90), 0)
for sgn, hg in ((-1, halves[0]), (1, halves[1])):
    cyl(f'PIG_ear{sgn}', (sgn * 0.16, 0, 0.62), 0.08, 0.12, M_pig, seg=10, r2=0.0, parent=hg)
pop(pig, T08_save)
for hg, sgn in zip(halves, (-1, 1)):
    key(hg, 'rotation_euler', T08_gone - 0.05, (0, 0, 0), ip='SINE', ease='EASE_IN'); key(hg, 'rotation_euler', T08_gone + 0.35, (0, sgn * math.radians(40), 0), ip='SINE', ease='EASE_OUT')

# ================================================================ HOME: day, child plays by the water tub, mosquito bites
story_floor('home_floor', XH - 9, XH + 9, (0.20, 0.12, 0.07), y0=-18.0)
backdrop('home_wall', XH - 9, XH + 9, 4.5, (0.30, 0.19, 0.12))
for k in range(16): box(f'HOME_plank{k}', XH - 9, XH + 9, 1.59, 1.6, 0.25 * k, 0.25 * k + 0.012, flat_mat('plank_line', (0.22, 0.13, 0.08)))
box('HOME_window', XH - 1.65, XH - 0.75, 1.55, 1.58, 1.35, 2.25, flat_mat('home_win', (0.95, 0.62, 0.40), emit=0.35))
sphere('HOME_sun', (XH - 1.2, 1.57, 1.8), 0.16, flat_mat('red_sun', RED, emit=1.6), sy=0.05, seg=24); halo('home_sun', (XH - 1.2, 1.5, 1.8), 0.7, (1.0, 0.25, 0.15), 1.0)
M_tubtile = flat_mat('tub_tile', (0.55, 0.62, 0.66))
for nm, x0, x1, z0, z1 in (('l', -0.55, -0.48, 0.0, 0.72), ('r', 0.48, 0.55, 0.0, 0.72), ('f', -0.48, 0.48, 0.0, 0.06)):
    box('HOME_tub_' + nm, XH + 1.0 + x0, XH + 1.0 + x1, -0.25, 0.45, z0, z1, M_tubtile)
box('HOME_tub_back', XH + 0.52, XH + 1.48, 0.38, 0.45, 0.06, 0.72, M_tubtile)
box('HOME_tub_water', XH + 0.52, XH + 1.48, -0.2, 0.38, 0.06, 0.62, flat_mat('tub_water', (0.25, 0.50, 0.70), 0.2, emit=0.2, alpha=0.55))
lamp('home_key', (XH - 2.0, -4.0, 3.0), (XH, 0, 1.0), (1.0, 0.82, 0.62), 170)
kid_h = stickman('kid_home', (XH - 0.35, 0, 0), 1.10, face=1)
pose(kid_h, T02, 'play', dur=0)
ball = sphere('HOME_ball', (XH + 0.05, -0.05, 0.16), 0.13, M_red, seg=16)
for k in range(8):
    t = T02 + 0.4 * k; key(ball, 'location', t, (XH + 0.05, -0.05, 0.16 if k % 2 == 0 else 0.55), ip='SINE', ease='EASE_OUT' if k % 2 else 'EASE_IN')
pose(kid_h, T02_bite + 0.15, dict(torso=-4, neck=-6, armN=40, elbN=60, armF=-20, elbF=20, legN=0, kneeN=0, legF=0, kneeF=0), dur=0.3)   # pulls the arm in

def mosquito(name, loc):
    r = empty('MOS_' + name, loc); Mb = flat_mat('aedes_black', (0.03, 0.03, 0.04), 0.5); Ms = flat_mat('aedes_white', (0.97, 0.97, 0.97), emit=0.5)
    sphere(f'MOS_{name}_thorax', (0, 0, 0), 0.17, Mb, sx=1.2, parent=r); sphere(f'MOS_{name}_head', (0.22, 0, -0.02), 0.08, Mb, parent=r)
    sphere(f'MOS_{name}_abdomen', (-0.42, 0, -0.06), 0.13, Mb, sx=2.7, sz=0.85, parent=r)
    for k in range(4): sphere(f'MOS_{name}_band{k}', (-0.27 - 0.15 * k, -0.01, -0.06), 0.135 * (1 - 0.12 * k), Ms, sx=0.18, sz=0.86, parent=r)
    tube(f'MOS_{name}_proboscis', [(0.29, 0, -0.04), (0.42, 0, -0.30)], 0.014, Mb, parent=r, res=2)
    for k, lx in enumerate((0.10, 0.0, -0.10)):
        tube(f'MOS_{name}_leg{k}', smooth_path([(lx, 0, -0.10), (lx + 0.15, 0, 0.04), (lx + 0.3, 0, -0.42)], 4), 0.014, Mb, parent=r, res=2)
    hg = empty(f'MOS_{name}_wing', (0, 0, 0.14), parent=r)
    sphere(f'MOS_{name}_wing_m', (-0.25, 0, 0.0), 0.30, flat_mat('aedes_wing', (0.85, 0.92, 1.0), 0.2, emit=0.3, alpha=0.35), sx=1.0, sy=0.05, sz=0.28, seg=14, parent=hg)
    return r, hg
mos, wing = mosquito('aedes', (XH + 1.0, -0.2, 0.95)); mos.scale = (0.16, 0.16, 0.16)
BITE = (XH - 0.06, -0.15, 0.82)
pts_ = [(T02 + 0.2, (XH + 1.0, -0.2, 0.95)), (T02 + 0.9, (XH + 0.6, -0.2, 1.25)), (T02 + 1.5, (XH + 0.25, -0.2, 0.95)), (T02_bite - 0.1, BITE)]
travel(mos, pts_)
t = T02; k = 0
while t < T02_bite:
    key(wing, 'rotation_euler', t, (0, math.radians(35 if k % 2 else -25), 0), ip='LINEAR'); t += 0.07; k += 1
key(wing, 'rotation_euler', T02_bite + 0.1, (0, math.radians(15), 0), ip='SINE')
travel(mos, [(T02_bite + 0.7, BITE), (T02_bite + 1.3, (XH + 0.7, -0.2, 1.5))])
dot = sphere('HOME_bite', (XH + 0.02, -0.12, 0.84), 0.03, M_red, seg=10); pop(dot, T02_bite + 0.05)

# ================================================================ PANEL: KAMAR over DARAH
story_floor('pnl_floor', XP - 9, XP + 9, (0.03, 0.03, 0.04), y0=-18.0)
backdrop('pnl_wall', XP - 9, XP + 9, 4.5, (0.05, 0.05, 0.07))
lamp('pnl_key', (XP, -4.5, 3.0), (XP, 0, 1.0), (0.95, 0.90, 0.85), 200)
panel('kamar', XP, 1.58, 2.05, 0.80, 'KAMAR')
panel('darah', XP, 0.55, 2.05, 1.00, 'DI DALAM DARAH')
box('PNL_mat', XP - 0.45, XP + 0.45, -0.18, 0.3, 1.19, 1.24, flat_mat('mat', (0.45, 0.28, 0.18)))
kid_p = stickman('kid_panel', (XP + 0.30, 0, 1.27), 0.62, face=1, shadow=False)
stand_at(kid_p, 0.0, (XP + 0.30, 0, 1.27), rot_y=-90); pose(kid_p, 0.0, 'lie', dur=0)
M_kidbody = new_mat('kid_fever', (0.97, 0.97, 0.96), 0.5, emit=0.55)
for o in bpy.data.objects:
    if o.name.startswith('FIG_kid_panel') and o.type == 'MESH' and o.data.materials and o.data.materials[0] == M_stick: o.data.materials[0] = M_kidbody
bk = bsdf_of(M_kidbody)
for t_, c in ((0.0, (0.97, 0.97, 0.96)), (T03_fever, (0.97, 0.97, 0.96)), (T03_fever + 0.6, (1.0, 0.55, 0.45)), (T05, (1.0, 0.55, 0.45)),
              (T06, (0.62, 0.64, 0.70)), (DUR, (0.62, 0.64, 0.70))):
    key_input(bk.inputs['Base Color'], t_, (*c, 1)); key_input(bk.inputs['Emission Color'], t_, (*c, 1))
thermo = empty('PNL_thermo', (XP + 0.62, -0.1, 1.32))
cyl('PNL_thermo_glass', (0, 0, 0), 0.035, 0.38, flat_mat('glass', (0.85, 0.88, 0.92), emit=0.4), seg=12, parent=thermo)
sphere('PNL_thermo_bulb', (0, 0, 0), 0.06, M_red, seg=12, parent=thermo)
fill = cyl('PNL_thermo_fill', (0, -0.02, 0), 0.022, 0.36, M_red, seg=10, parent=thermo)
key(fill, 'scale', 0.0, (1, 1, 0.25)); key(fill, 'scale', T03_fever, (1, 1, 0.25), ip='SINE', ease='EASE_OUT'); key(fill, 'scale', T03_fever + 0.7, (1, 1, 1.0))
key(fill, 'scale', T05, (1, 1, 1.0), ip='CONSTANT'); key(fill, 'scale', T06 - 0.05, (1, 1, 0.3), ip='CONSTANT')
# the vessel in DARAH: two walls, cells flowing, virus multiplying, platelets disappearing, plasma leaking (S06)
M_wall = flat_mat('vessel_wall', (0.72, 0.15, 0.14), emit=0.3)
for z in (0.88, 0.24):
    box(f'PNL_wall{z}', XP - 0.98, XP + 0.98, -0.12, 0.2, z - 0.04, z + 0.04, M_wall, origin='center')
for j, z in enumerate((0.42, 0.56, 0.70)):
    rbc_flow(f'pnl_rbc{j}', [(XP - 0.98, -0.05, z), (XP + 0.98, -0.05, z)], T03 - 0.3, T05 + 0.1, speed=0.9, gap=0.32, r=0.045)
    rbc_flow(f'pnl_rbc_b{j}', [(XP - 0.98, -0.05, z), (XP + 0.98, -0.05, z)], T06 - 0.3, T07 + 0.1, speed=0.55, gap=0.22, r=0.045)
rv = random.Random(5)
for k in range(12):
    v = virus(f'pnl_v{k}', (XP + rv.uniform(-0.85, 0.85), -0.08, rv.uniform(0.36, 0.76)), 0.035, m=M_red, spikes=10)
    pop(v, T03_blood + (T03_fever + 0.6 - T03_blood) * k / 12); vanish(v, T05 + 0.05, 0.05)
M_plt = flat_mat('platelet', (0.96, 0.92, 0.78), emit=0.7)
plts = [sphere(f'PNL_plt{k}', (XP - 0.85 + 0.14 * k, -0.09, 0.38 + 0.36 * ((k * 7) % 5) / 4), 0.028, M_plt, sx=1.0, sy=0.4, sz=0.55, seg=10) for k in range(13)]
for k, o in enumerate(sorted(plts, key=lambda o_: rv.random())):
    if k < 10: vanish(o, T04 + (T04_down + 0.4 - T04) * k / 10, 0.1)
M_plasma = flat_mat('plasma', (1.0, 0.86, 0.35), 0.4, emit=0.8, alpha=0.85)
for k, x in enumerate((XP - 0.6, XP - 0.1, XP + 0.4, XP + 0.8)):
    pore = sphere(f'PNL_pore{k}', (x, -0.13, 0.24), 0.03, M_plasma, sy=0.3, seg=8); pop(pore, T06_leak + 0.06 * k)
    for i in range(3):
        d = sphere(f'PNL_drop{k}{i}', (x, -0.1, 0.30), 0.022, M_plasma, seg=8); t0 = T06_leak + 0.2 + 0.25 * i + 0.05 * k
        show(d, t0, T07 + 0.1); travel(d, [(t0, (x, -0.1, 0.30)), (t0 + 0.7, (x + 0.03 * (i - 1), -0.1, 0.10))])

# ================================================================ WAKE: morning, fever gone, then the red light of the critical phase
story_floor('wake_floor', XW - 9, XW + 9, (0.16, 0.11, 0.08), y0=-18.0)
backdrop('wake_wall', XW - 9, XW + 9, 4.5, (0.24, 0.17, 0.12))
for k in range(16): box(f'WAKE_plank{k}', XW - 9, XW + 9, 1.59, 1.6, 0.25 * k, 0.25 * k + 0.012, flat_mat('plank_line2', (0.17, 0.12, 0.08)))
box('WAKE_window', XW + 0.7, XW + 1.4, 1.55, 1.58, 1.45, 2.15, flat_mat('wake_win', (1.0, 0.90, 0.72), emit=0.7))
halo('wake_sun', (XW + 1.0, 1.5, 1.7), 0.8, (1.0, 0.85, 0.6), 0.9)
box('WAKE_mat', XW - 1.0, XW + 0.3, -0.3, 0.4, 0.0, 0.06, flat_mat('mat2', (0.45, 0.28, 0.18)))
lamp('wake_key', (XW - 2.0, -4.0, 3.0), (XW, 0, 1.0), (1.0, 0.88, 0.75), 170)
red_l = lamp('wake_red', (XW, -3.0, 2.5), (XW - 0.3, 0, 0.6), (1.0, 0.08, 0.05), 0)
for t_, e in ((0.0, 0), (T05_but - 0.1, 0), (T05_but + 0.3, 260), (T05_crit, 150), (T05_crit + 0.3, 330), (T06, 330)):
    red_l.data.energy = e; red_l.data.keyframe_insert('energy', frame=fr(t_))
kid_w = stickman('kid_wake', (XW - 0.75, 0, 0.06), 1.10, face=1)
stand_at(kid_w, 0.0, (XW + 0.2, 0, 0.13), rot_y=-90); pose(kid_w, 0.0, 'lie', dur=0)
stand_at(kid_w, T05_calm, (XW + 0.2, 0, 0.13), rot_y=-90, ip='SINE'); stand_at(kid_w, T05_calm + 0.6, (XW - 0.35, 0, -0.44), rot_y=0, ip='SINE')
hold(kid_w, T05_calm); pose(kid_w, T05_calm + 0.6, 'sit_up', dur=0.6)
mom_w = stickman('mom_wake', (XW + 0.25, 0, 0), 1.60, face=-1)
pose(mom_w, T05, 'stand', dur=0); pose(mom_w, T05_ok, 'hug', dur=0.4); hold(mom_w, T05_but); pose(mom_w, T05_crit + 0.2, 'shock', dur=0.35)
tag('WAKE_tag', [('FASE KRITIS', 2.4, M_white)], (XW - 0.2, -0.4, 2.05), T05_crit, T06 - 0.15, red=True, d=4.0)

# ================================================================ ICU: cold blue-grey, monitor, IV, parents
story_floor('icu_floor', XI - 9, XI + 9, (0.06, 0.08, 0.10), y0=-18.0)
backdrop('icu_wall', XI - 9, XI + 9, 4.5, (0.11, 0.14, 0.17))
box('ICU_window', XI - 3.0, XI - 0.9, 1.55, 1.58, 1.1, 2.6, flat_mat('icu_night', (0.04, 0.05, 0.10)))
skyline('icu_city', XI - 2.95, XI - 0.95, 1.545, (0.08, 0.09, 0.14), seed=11, hmin=0.3, hmax=1.2, zbase=1.1)
for xx in (XI - 3.0, XI - 1.95, XI - 0.95): box(f'ICU_mullion{xx:.1f}', xx - 0.03, xx + 0.03, 1.53, 1.545, 1.1, 2.6, flat_mat('mullion', (0.20, 0.23, 0.27)))
M_bed = flat_mat('bed', (0.70, 0.74, 0.78), emit=0.15)
box('ICU_bed', XI - 0.9, XI + 0.5, -0.3, 0.5, 0.55, 0.68, M_bed); box('ICU_bed_leg1', XI - 0.85, XI - 0.78, 0.0, 0.1, 0.0, 0.55, M_bed); box('ICU_bed_leg2', XI + 0.38, XI + 0.45, 0.0, 0.1, 0.0, 0.55, M_bed)
kid_i = stickman('kid_icu', (XI + 0.35, 0, 0.74), 1.10, face=1, shadow=False)
stand_at(kid_i, 0.0, (XI + 0.35, 0, 0.74), rot_y=-90); pose(kid_i, 0.0, 'lie', dur=0)
M_kidicu = new_mat('kid_pale', (0.80, 0.82, 0.86), 0.5, emit=0.3)
for o in bpy.data.objects:
    if o.name.startswith('FIG_kid_icu') and o.type == 'MESH' and o.data.materials and o.data.materials[0] == M_stick: o.data.materials[0] = M_kidicu
cyl('ICU_pole', (XI - 0.95, 0.05, 0.0), 0.015, 1.75, M_bed, seg=8)
box('ICU_bag', XI - 1.03, XI - 0.87, 0.0, 0.08, 1.45, 1.70, flat_mat('ivbag', (0.85, 0.92, 1.0), emit=0.3, alpha=0.7))
tube('ICU_line', smooth_path([(XI - 0.95, 0.04, 1.45), (XI - 0.85, 0.0, 1.0), (XI - 0.45, -0.05, 0.78)], 6), 0.006, M_bed, res=2)
mon = empty('ICU_mon', (XI + 0.80, 0.0, 1.35))
box('ICU_mon_case', -0.32, 0.32, -0.03, 0.03, -0.22, 0.22, flat_mat('moncase', (0.10, 0.11, 0.13)), origin='center', parent=mon)
cyl('ICU_mon_stand', (XI + 0.80, 0.05, 0.0), 0.02, 1.13, M_bed, seg=8)
M_trace = flat_mat('trace', (0.2, 1.0, 0.45), emit=2.0)
bpm = 140; per = 60.0 / bpm; pts = []; tt = T07; t1_ = T08
while tt <= t1_:
    u = (tt - T07) % per; amp = 1.0 if tt < T07_drop else 0.45
    v = amp * (math.exp(-((u - 0.10) / 0.012) ** 2) - 0.25 * math.exp(-((u - 0.13) / 0.012) ** 2)) + 0.12 * math.exp(-((u - 0.25) / 0.04) ** 2)
    pts.append((-0.28 + 0.56 * (tt - T07) / (t1_ - T07), -0.04, -0.05 + 0.14 * v)); tt += 1 / 60
trace = tube('ICU_trace', pts, 0.006, M_trace, parent=mon, res=2); extend(trace, T07, T08)
glow(M_trace, [(T07_life - 0.2, 2.0), (T07_life, 2.4), (T07_icu, 2.0)])
dad_i = stickman('dad_icu', (XI - 1.45, 0.3, 0), 1.72, face=1); mom_i = stickman('mom_icu', (XI - 1.85, 0.35, 0), 1.60, face=1)
pose(mom_i, T07, 'stand', dur=0); pose(mom_i, T07_life + 0.1, 'shock', dur=0.35); pose(dad_i, T07, 'stand', dur=0); pose(dad_i, T07_life + 0.2, 'hug', dur=0.4)
sign_icu = text('ICU_sign', 'RUANG INTENSIF', (XI - 0.2, 1.5, 2.35), 0.16, flat_mat('icu_sign', (0.6, 0.9, 1.0), emit=1.2)); pop(sign_icu, T07_icu)
lamp('icu_key', (XI - 1.0, -4.0, 3.2), (XI - 0.2, 0, 0.9), (0.70, 0.85, 1.0), 170)

# ================================================================ BATH: drain and close the tub
story_floor('bath_floor', XB - 9, XB + 9, (0.12, 0.14, 0.15), y0=-18.0)
backdrop('bath_wall', XB - 9, XB + 9, 4.5, (0.24, 0.29, 0.31))
for k in range(14): box(f'BATH_tileh{k}', XB - 9, XB + 9, 1.59, 1.6, 0.3 * k, 0.3 * k + 0.01, flat_mat('grout', (0.17, 0.21, 0.23)))
for k in range(-30, 31): box(f'BATH_tilev{k}', XB + 0.3 * k, XB + 0.3 * k + 0.01, 1.59, 1.6, 0.0, 1.5, flat_mat('grout', (0.17, 0.21, 0.23)))
box('BATH_window', XB - 1.6, XB - 0.8, 1.55, 1.585, 1.7, 2.4, flat_mat('bath_win', (0.85, 0.92, 0.95), emit=0.6))
for nm, x0, x1, z0, z1 in (('l', -0.70, -0.62, 0.0, 0.85), ('r', 0.62, 0.70, 0.0, 0.85), ('f', -0.62, 0.62, 0.0, 0.07)):
    box('BATH_tub_' + nm, XB + 0.4 + x0, XB + 0.4 + x1, -0.3, 0.5, z0, z1, flat_mat('bath_tile', (0.62, 0.70, 0.74)))
lvl = level_box('LVL_bath', 0.75); lvl.location.x = XB
water_body('BATH_water', [(XB - 0.22, 0.07), (XB - 0.22, 0.85), (XB + 1.02, 0.85), (XB + 1.02, 0.07)], -0.25, 0.42, flat_mat('bath_water', (0.30, 0.58, 0.80), 0.2, emit=0.25, alpha=0.6), lvl)
level(lvl, [(T09_drain, 0.75), (T09_drain + 0.9, 0.08)])
lar = particles('BATH_larva', 8, (XB - 0.1, -0.15, 0.2), (XB + 0.9, 0.2, 0.7), 0.022, flat_mat('larva', (0.10, 0.08, 0.06)), T09 - 0.3, T09_drain + 0.5, stagger=0.2)
lid = box('BATH_lid', -0.72, 0.72, -0.34, 0.54, 0.0, 0.05, M_wood)
travel(lid, [(0.0, (XB + 3.2, 0, 0.86)), (T09_close, (XB + 3.2, 0, 0.86)), (T09_close + 0.55, (XB + 0.4, 0, 0.86))])
lamp('bath_key', (XB - 1.5, -4.0, 3.0), (XB, 0, 1.0), (1.0, 0.95, 0.85), 200)
halo('bath_lamp', (XB - 0.5, 1.5, 2.6), 0.9, (1.0, 0.95, 0.85), 0.8)
dad_b = stickman('dad_bath', (XB - 0.65, 0, 0), 1.72, face=1)
stand_at(dad_b, 0.0, (XB - 0.70, 0, -0.44)); pose(dad_b, 0.0, 'crouch', dur=0)
t = T09; k = 0
while t < T09_close:
    pose(dad_b, t, dict(armN=68 if k % 2 else 90, elbN=25 if k % 2 else 8), dur=0); t += 0.3; k += 1
mom_b = stickman('mom_bath', (XB + 1.45, 0, 0), 1.60, face=-1); kid_b = stickman('kid_bath', (XB + 1.85, 0, 0), 1.10, face=-1)
pose(mom_b, T09_close - 0.2, 'stand', dur=0); pose(mom_b, T09_close + 0.2, 'reach', dur=0.35); pose(mom_b, T09_check + 0.1, 'stand', dur=0.35)
pose(kid_b, T09_check, 'stand', dur=0); pose(kid_b, T09_check + 0.4, 'reach', dur=0.35)

# ================================================================ transitions, closing card
dips([T02, T03, T05, T06, T07, T08, T09]); vignette(0.45); letterbox(0.18)
for p_ in (dad, mom, kid, kid_h, kid_p, kid_w, mom_w, kid_i, dad_i, mom_i, dad_b, mom_b, kid_b): outline_figure(p_, 0.010 if p_['h'] > 1 else 0.006)
outline([o for o in bpy.data.objects if o.name.split('_')[0] in ('BILL', 'PIG', 'HOME', 'BATH', 'ICU', 'CASH', 'WAKE') and o.type in ('MESH', 'CURVE') and 'water' not in o.name and 'plank' not in o.name and 'tile' not in o.name and 'mullion' not in o.name], 0.012)
for p_, a, b in ((mom, 0.0, T02), (kid, 0.0, T02), (mom, T08, T09), (kid, T08, T09), (mom_i, T07, T08), (dad_i, T07, T08), (mom_b, T09, DUR), (kid_b, T09, DUR)): bob(p_, a, b)
blackout(T09_end + 0.15, T09_end + 0.6, alpha=0.9)
M_cardw = flat_mat('card_w', (1, 1, 1), emit=1.0); M_cardr = flat_mat('card_r', RED, emit=1.4)
hud_label('card', [('WASPADA SAAT DEMAM TURUN', 0.020, M_cardr), ('sakit perut hebat - muntah terus', 0.0135, M_cardw),
                   ('gusi/hidung berdarah - lemas, gelisah', 0.0135, M_cardw), ('SEGERA KE IGD', 0.026, M_cardw),
                   ('3M PLUS: KURAS - TUTUP - DAUR ULANG', 0.0145, M_cardw)], 0.5, 0.42, T09_end + 0.4, plate=new_mat('card_plate', (0.0, 0.0, 0.0), 1.0, alpha=0.0))
hud_label('note', [('Kisah ilustrasi. Biaya berbeda tiap rumah sakit', 0.0115, M_cardw), ('dan tingkat keparahan. Edukasi umum, bukan', 0.0115, M_cardw),
                   ('pengganti dokter. Sumber: WHO, Kemenkes RI', 0.0115, M_cardw)], 0.5, 0.58, T09_end + 0.6, plate=new_mat('note_plate', (0.0, 0.0, 0.0), 1.0, alpha=0.0))
flat_look(ambient=1.0, lens=80)                                    # after every screen-fixed object exists
hud_finish()

# ================================================================ camera: front, slight drift, cuts hidden by the dips
def P(x, Hv=6.0, horizon=0.66):
    """Side view through an 80 mm lens: Hv = visible height in metres, the floor line at `horizon` (fraction from the top)."""
    zc = (horizon - 0.5) * Hv; dist = Hv * 80 / 36; return ((x, -dist, zc), (x, 0.0, zc))
shot(0.0, T02, P(XC + 0.55, 4.6), end=P(XC + 0.55, 4.2), cut=True)
shot(T02, T03, P(XH + 0.45, 4.6), end=P(XH + 0.35, 4.2), cut=True)
shot(T03, T05, P(XP, 5.6, 0.60), end=P(XP, 5.4, 0.60), cut=True)
shot(T05, T06, P(XW - 0.25, 4.4), end=P(XW - 0.3, 4.0), cut=True)
shot(T06, T07, P(XP, 5.6, 0.60), end=P(XP, 5.4, 0.60), cut=True)
shot(T07, T08, P(XI - 0.55, 6.6), end=P(XI - 0.5, 6.2), cut=True)
shot(T08, T09, P(XC - 0.6, 4.4), end=P(XC - 0.6, 4.1), cut=True)
shot(T09, DUR, P(XB + 0.45, 6.4), end=P(XB + 0.45, 6.1), cut=True)
if MODE == 'none':
    for nm, pose_, p in (('cash dad head', P(XC + 0.55, 4.6), (XC - 0.15, 0, 1.72)), ('cash floor', P(XC + 0.55, 4.6), (XC, 0, 0)), ('cash L', P(XC + 0.55, 4.6), (XC - 0.6, 0, 1)),
                         ('panel top', P(XP, 5.6, 0.60), (XP, 0, 1.98)), ('panel bottom', P(XP, 5.6, 0.60), (XP, 0, 0.05)), ('icu mom', P(XI - 0.55, 6.6), (XI - 1.95, 0, 1.6)),
                         ('icu mon', P(XI - 0.55, 6.6), (XI + 1.12, 0, 1.35)), ('bath L', P(XB + 0.45, 6.4), (XB - 0.9, 0, 1)), ('bath R', P(XB + 0.45, 6.4), (XB + 1.95, 0, 1))):
        print(f'{nm:16s} on screen (x, y):', project(pose_, p))
render_main()
