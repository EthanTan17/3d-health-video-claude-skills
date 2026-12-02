"""dbd_video.py - "Tagihan 28 juta karena DBD" (Indonesian, 35 s, regret story told by the family: "kami").
Chain: mosquito bite -> virus in blood -> high fever -> platelets fall -> fever drops = critical phase -> capillaries leak plasma
-> blood pressure falls, shock -> intensive care -> survives, savings gone -> regret: 3M Plus + check at warning signs.

Sets side by side, hard cuts only:
  BILL   x = 0    family of three holograms, floating hospital bill (hook S01, return S08), piggy bank, body close-ups (S05, S07)
  BITE   x = 40   skin slab in section, Aedes mosquito lands and bites, virus enters a capillary (S02)
  BLOOD  x = 80   cut-open vessel: red cells, virus swarm, platelets that disappear (S03, S04)
  LEAK   x = 120  capillary with pores: plasma leaks out and pools below, red cells crowd (S06)
  TANK   x = 160  bak mandi in section: larvae, water drained, lid closed (S09)
The bill amount is a dramatised story figure: the closing card says "Kisah ilustrasi".
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'med_extras.py'), encoding='utf8').read())

# ---------------------------------------------------------------- cues
T01 = T('S01'); T01_juta = T('S01', 'juta'); T01_bill = T('S01', 'tagihan'); T01_rs = T('S01', 'sakit')
T02 = T('S02'); T02_bite = T('S02', 'gigitan'); T02_day = T('S02', 'siang')
T03 = T('S03'); T03_blood = T('S03', 'darah'); T03_fever = T('S03', 'demam')
T04 = T('S04'); T04_down = T('S04', 'turun')
T05 = T('S05'); T05_calm = T('S05', 'reda'); T05_ok = T('S05', 'sembuh'); T05_crit = T('S05', 'kritis')
T06 = T('S06'); T06_leak = T('S06', 'bocor'); T06_seep = T('S06', 'merembes')
T07 = T('S07'); T07_drop = T('S07', 'anjlok'); T07_shock = T('S07', 'syok'); T07_life = T('S07', 'nyawa'); T07_icu = T('S07', 'intensif')
T08 = T('S08'); T08_safe = T('S08', 'selamat'); T08_save = T('S08', 'tabungan'); T08_gone = T('S08', 'habis')
T09 = T('S09'); T09_drain = T('S09', 'menguras'); T09_close = T('S09', 'menutup'); T09_check = T('S09', 'periksa'); T09_end = T('S09', end=True)
XB, XM, XD, XL, XT = 0.0, 40.0, 80.0, 120.0, 160.0

studio_world()
for c, d, w in (((XB, 0, 1.3), 6.0, 240), ((XM, 0, 0.2), 5.0, 220), ((XD, 0.3, 1.0), 6.0, 260), ((XL, 0.3, 0.8), 6.0, 260), ((XT, 0, 0.8), 5.5, 230)):
    rim_lights(c, dist=d, watts=w)

M_paper = new_mat('paper', (0.96, 0.95, 0.92), 0.6)
M_inkd = new_mat('ink_dark', (0.10, 0.12, 0.18), 0.6)
M_red_ink = new_mat('ink_red', (0.85, 0.06, 0.05), 0.5, emit=0.4)
M_patient = new_mat('patient_body', (0.25, 0.65, 1.00), 0.30, emit=0.35, alpha=0.24)

# ================================================================ BILL set: family + floating bill
father, AF = body_ghost('father', (XB - 0.80, 0.70, 0.0), h=1.80)
mother, AM = body_ghost('mother', (XB + 0.80, 0.70, 0.0), h=1.66)
child, AC = body_ghost('child', (XB, 0.45, 0.0), h=1.20, m=M_patient)
for r, sg in ((father, -1), (mother, 1)):                                       # the parents step back when the bill lands
    p0 = tuple(r.location); p1 = (p0[0] + sg * 0.12, p0[1] + 0.35, p0[2])
    for t, p, ip in ((T01_bill - 0.1, p0, 'SINE'), (T01_bill + 0.35, p1, 'CONSTANT'), (T02 - 0.05, p0, 'CONSTANT'),   # reset while the camera is away
                     (T08_gone - 0.1, p0, 'SINE'), (T08_gone + 0.35, p1, 'CONSTANT')):
        key(r, 'location', t, p, ip=ip, ease='EASE_OUT' if ip == 'SINE' else None)

BILL_AT = (XB, -0.35, 1.28)
bill = empty('BILL_root', (BILL_AT[0], BILL_AT[1], BILL_AT[2] + 4.0)); bill.scale = (1.0, 1.0, 1.0)
box('BILL_paper', -0.62, 0.62, -0.01, 0.01, 0.0, 1.25, M_paper, parent=bill)
box('BILL_band', -0.62, 0.62, -0.02, -0.011, 1.05, 1.25, M_red_ink, parent=bill)
text('BILL_title', 'TAGIHAN RUMAH SAKIT', (0, -0.03, 1.15), 0.09, M_white, parent=bill)
for k, (a, b) in enumerate((('Rawat inap', '4 hari'), ('Ruang intensif', '1 hari'), ('Lab & obat', ''), ('Infus & tindakan', ''))):
    text(f'BILL_l{k}', a, (-0.22, -0.02, 0.92 - k * 0.12), 0.068, M_inkd, parent=bill)
    if b: text(f'BILL_r{k}', b, (0.40, -0.02, 0.92 - k * 0.12), 0.068, M_inkd, parent=bill)
box('BILL_rule', -0.52, 0.52, -0.02, -0.011, 0.42, 0.43, M_inkd, parent=bill)
text('BILL_total', 'TOTAL', (0, -0.02, 0.33), 0.075, M_inkd, parent=bill)
AMOUNTS = ['Rp 1.250.000', 'Rp 4.800.000', 'Rp 9.300.000', 'Rp 15.700.000', 'Rp 21.400.000', 'Rp 26.900.000', 'Rp 28.000.000']
roll = [T01 + 0.15 + k * (T01_juta - T01 - 0.15) / (len(AMOUNTS) - 1) for k in range(len(AMOUNTS))]
for k, (amt, t) in enumerate(zip(AMOUNTS, roll)):
    o = text(f'BILL_amt{k}', amt, (0, -0.025, 0.14), 0.15, M_red_ink if k == len(AMOUNTS) - 1 else M_inkd, parent=bill)
    show(o, t, roll[k + 1] if k + 1 < len(roll) else None)
for t, z, ip in ((T01, BILL_AT[2] + 4.0, 'SINE'), (T01 + 0.45, BILL_AT[2], 'SINE'), (T02 - 0.05, BILL_AT[2], 'CONSTANT'), (T02, BILL_AT[2] + 30, 'CONSTANT'),
                 (T08 - 0.05, BILL_AT[2] + 30, 'CONSTANT'), (T08, BILL_AT[2] + 4.0, 'SINE'), (T08 + 0.40, BILL_AT[2], 'SINE')):
    key(bill, 'location', t, (BILL_AT[0], BILL_AT[1], z), ip=ip, ease='EASE_OUT' if ip == 'SINE' else None)

def half_shell(name, r, side, m, sx=1.0, sy=1.0, sz=1.0, parent=None):
    """One half (x >= 0 for side=+1, x <= 0 for side=-1) of an ellipsoid shell, open on the cut."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x * side < -1e-4], context='VERTS')
    for v in bm.verts: v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, parent)

M_pig = new_mat('piggy', (0.98, 0.55, 0.66), 0.4, spec=0.5)
pig = empty('PIG_root', (XB + 0.55, -0.9, 0.98)); pig.scale = (0.65, 0.65, 0.65); halves = []
for side in (-1, 1):
    hg = empty(f'PIG_hinge{side}', (0, 0, -0.34), parent=pig)                  # hinge at the belly: the halves fall apart sideways
    half_shell(f'PIG_half{side}', 0.38, side, M_pig, sx=1.25, sy=0.95, sz=0.9, parent=hg).location = (0, 0, 0.34)
    halves.append(hg)
cyl('PIG_snout', (0.46, 0, 0.32), 0.12, 0.12, M_pig, seg=16, parent=halves[1]).rotation_euler = (0, math.radians(90), 0)
for sg, hg in ((-1, halves[0]), (1, halves[1])):
    cyl(f'PIG_ear{sg}', (sg * 0.16, 0, 0.62), 0.08, 0.12, M_pig, seg=10, r2=0.0, parent=hg)
    for dx in (0.22, 0.10): cyl(f'PIG_leg{sg}{dx}', (sg * dx * 1.4, 0, -0.04), 0.06, 0.14, M_pig, seg=10, down=True, parent=hg)
box('PIG_slot', -0.12, 0.12, -0.03, 0.03, 0.335, 0.345, M_inkd, origin='center', parent=pig)
pop(pig, T08_save); vanish(pig, T09 - 0.05, 0.05)
for hg, sg in zip(halves, (-1, 1)):
    key(hg, 'rotation_euler', T08_gone - 0.05, (0, 0, 0), ip='SINE', ease='EASE_IN'); key(hg, 'rotation_euler', T08_gone + 0.35, (0, sg * math.radians(38), 0), ip='SINE', ease='EASE_OUT')

# child: fever (warm) -> calm (S05) -> pale in shock (S07) -> cared for (cyan)
b_ = bsdf_of(M_patient)
for t, c, e in ((0.0, (0.25, 0.65, 1.0), 0.35), (T03_fever, (0.25, 0.65, 1.0), 0.35), (T03_fever + 0.8, (1.0, 0.30, 0.15), 0.9), (T05_calm, (1.0, 0.30, 0.15), 0.9),
                (T05_calm + 0.9, (0.45, 0.70, 0.95), 0.4), (T07_drop, (0.45, 0.70, 0.95), 0.4), (T07_drop + 0.8, (0.62, 0.62, 0.68), 0.15), (T07_icu, (0.62, 0.62, 0.68), 0.15),
                (T07_icu + 0.8, (0.25, 0.65, 1.0), 0.35)):
    key_input(b_.inputs['Base Color'], t, (*c, 1)); key_input(b_.inputs['Emission Color'], t, (*c, 1)); key_input(b_.inputs['Emission Strength'], t, e)
hotspot('crit', AC['heart'], 0.06, T05_crit, T06, m=M_bad)
care = tube('BODY_care_ring', [(XB + 0.36 * math.cos(a * PI / 16), 0.45 + 0.36 * math.sin(a * PI / 16), 0.75) for a in range(33)], 0.02, M_good, res=3)
pop(care, T07_icu); vanish(care, T08 - 0.05, 0.05)

# ================================================================ BITE set: skin in section, Aedes mosquito
M_skin_top = new_mat('skin_top', (0.93, 0.70, 0.58), 0.6)
M_black = new_mat('aedes_black', (0.04, 0.04, 0.05), 0.4, spec=0.4)
M_stripe = new_mat('aedes_stripe', (0.97, 0.97, 0.97), 0.4, emit=0.3)
M_wing = new_mat('aedes_wing', (0.80, 0.90, 1.0), 0.15, emit=0.2, alpha=0.30)
box('BITE_skin', XM - 6, XM + 6, -0.02, 3.0, -0.14, 0.0, M_skin_top)             # epidermis
box('BITE_deep', XM - 6, XM + 6, 0.30, 3.0, -1.6, -0.14, M_tissue_in)            # deeper tissue, its cut face behind the capillary
cap = artery('bite_cap', XM - 6, XM + 6, -0.45, 0.20, 0.06)

def mosquito(name, loc):
    """Stylised Aedes aegypti, head toward +X, about 1.3 m long at this scale. Returns (root, wings)."""
    r = empty('MOS_' + name, loc)
    sphere(f'MOS_{name}_thorax', (0, 0, 0), 0.17, M_black, sx=1.2, sz=1.0, parent=r)
    sphere(f'MOS_{name}_head', (0.22, 0, -0.02), 0.08, M_black, parent=r)
    ab = empty(f'MOS_{name}_abd', (-0.14, 0, -0.02), parent=r); ab.rotation_euler = (0, math.radians(-12), 0)
    sphere(f'MOS_{name}_abdomen', (-0.32, 0, 0), 0.13, M_black, sx=2.7, sz=0.85, parent=ab)
    for k in range(4):
        x = -0.15 - k * 0.15; rr = 0.135 * math.sqrt(max(0.05, 1 - ((x + 0.32) / 0.36) ** 2))
        tube(f'MOS_{name}_band{k}', [(x, rr * 1.02 * math.cos(a * PI / 8), rr * 0.88 * math.sin(a * PI / 8)) for a in range(17)], 0.014, M_stripe, parent=ab, res=2)
    tube(f'MOS_{name}_lyre', [(0.08, -0.17, 0.05), (-0.02, -0.18, 0.11), (-0.10, -0.165, 0.05)], 0.012, M_stripe, parent=r, res=2)
    tube(f'MOS_{name}_proboscis', [(0.29, 0, -0.04), (0.40, 0, -0.25), (0.46, 0, -0.56)], 0.012, M_black, parent=r, res=2)
    for k, (lx, ly) in enumerate(((0.10, 1), (0.0, 1), (-0.10, 1), (0.10, -1), (0.0, -1), (-0.10, -1))):
        a = lx * 2.2
        pts = [(lx, ly * 0.06, -0.10), (lx + 0.12 + a, ly * 0.22, 0.04), (lx + 0.28 + a * 1.5, ly * 0.34, -0.42)]
        tube(f'MOS_{name}_leg{k}', smooth_path(pts, 4), 0.012, M_black, parent=r, res=2)
        tube(f'MOS_{name}_legw{k}', [pts[2], (pts[2][0] + 0.02, pts[2][1] * 1.03, pts[2][2] - 0.10)], 0.013, M_stripe, parent=r, res=2)
    wings = []
    for sg in (-1, 1):
        hg = empty(f'MOS_{name}_wh{sg}', (0.0, sg * 0.06, 0.12), parent=r)
        sphere(f'MOS_{name}_wing{sg}', (-0.08, sg * 0.32, 0.0), 0.32, M_wing, sx=0.42, sy=1.0, sz=0.04, seg=14, parent=hg); wings.append((hg, sg))
    return r, wings

mos, wings = mosquito('aedes', (XM - 3.0, -0.5, 2.0)); mos.scale = (1.3, 1.3, 1.3)
LAND = (XM + 0.15, -0.5, 0.72)
travel(mos, [(0.0, (XM - 3.0, -0.5, 2.0)), (T02, (XM - 3.0, -0.5, 2.0)), (T02_bite - 0.15, LAND)])
key(mos, 'location', T02_bite + 0.6, LAND, ip='LINEAR'); key(mos, 'location', T02_bite + 0.9, (LAND[0], LAND[1], LAND[2] - 0.08), ip='SINE', ease='EASE_IN_OUT')
for hg, sg in wings:                                                            # buzzing while flying, folded after landing
    t = T02 - 0.6; k = 0
    while t < T02_bite - 0.1:
        key(hg, 'rotation_euler', t, (sg * math.radians(28 if k % 2 else -18), 0, 0), ip='LINEAR'); t += 0.1; k += 1
    key(hg, 'rotation_euler', T02_bite + 0.1, (sg * math.radians(-6), 0, sg * math.radians(65)), ip='SINE', ease='EASE_OUT')   # folded back over the abdomen
for k in range(6):
    v = virus(f'bite_v{k}', (LAND[0] + 0.62, 0.12, -0.40 + 0.04 * (k % 2)), 0.07, spikes=10); pop(v, T02_bite + 0.35 + 0.08 * k, dur=0.18)
    travel(v, [(T02_bite + 0.45 + 0.08 * k, (LAND[0] + 0.62, 0.12, -0.43)), (T03 + 0.2, (LAND[0] + 3.2 + 0.4 * k, 0.12, -0.45 + 0.05 * (k % 3 - 1)))])

# ================================================================ BLOOD set: red cells, virus swarm, platelets
ZB, RB = 1.0, 0.55
artery('blood', XD - 6, XD + 6, ZB, RB, 0.14)
for j, ln in enumerate(lumen_lanes(XD - 6, XD + 6, ZB, RB, n=3)): rbc_flow(f'blood_rbc{j}', ln, T03 - 0.3, T05 + 0.1, speed=1.6, gap=0.85)
rv = random.Random(12); vs = []
for k in range(14):                                                             # viruses spread through the lumen only
    v = virus(f'blood_v{k}', (XD + rv.uniform(-2.0, 2.0), RB * rv.uniform(0.2, 0.45), ZB + rv.uniform(-0.33, 0.33)), 0.09, spikes=12)
    pop(v, T03_blood + (T03_fever + 0.6 - T03_blood) * k / 14); vs.append(v)
for k, v in enumerate(vs): drift(v, T03_fever, T05, amp=0.05, period=1.2 + 0.1 * (k % 4))
M_plt = new_mat('platelet', (0.98, 0.86, 0.55), 0.4, emit=0.5)
rnd_ = random.Random(21); plts = []
for k in range(16):
    p = (XD - 2.4 + 0.3 * k + rnd_.uniform(-0.1, 0.1), RB * rnd_.uniform(0.15, 0.45), ZB + rnd_.uniform(-0.38, 0.38))
    o = sphere(f'BLOOD_plt{k}', p, 0.075, M_plt, sx=1.0, sy=0.35, sz=0.55, seg=10); o.rotation_euler = (0, rnd_.uniform(0, PI), 0); plts.append(o)
for k, o in enumerate(sorted(plts, key=lambda o_: rnd_.random())):
    if k < 13: vanish(o, T04 + (T04_down + 0.5 - T04) * k / 13, 0.12)                # 13 of 16 disappear, 3 are left

# ================================================================ LEAK set: capillary with pores, plasma out, cells crowd
ZL, RL = 1.0, 0.45
artery('leak', XL - 6, XL + 6, ZL, RL, 0.10)
for j, ln in enumerate(lumen_lanes(XL - 6, XL + 6, ZL, RL, n=2)): rbc_flow(f'leak_rbc{j}', ln, T06 - 0.3, T07, speed=1.4, gap=0.80)
for j, ln in enumerate(lumen_lanes(XL - 6, XL + 6, ZL, RL, n=3)): rbc_flow(f'leak_rbc_x{j}', ln, T06_seep, T07, speed=0.9, gap=0.55)   # thicker blood
M_plasma = new_mat('plasma', (1.0, 0.86, 0.35), 0.35, emit=0.7, alpha=0.75)
for k, x in enumerate((XL - 1.6, XL - 0.5, XL + 0.6, XL + 1.7)):
    pore = sphere(f'LEAK_pore{k}', (x, -0.01, ZL - RL - 0.05), 0.05, M_bad, sy=0.3, seg=10); pop(pore, T06_leak + 0.08 * k)
    for i in range(4):
        d = sphere(f'LEAK_drop{k}{i}', (x, 0.15, ZL - RL * 0.6), 0.05, M_plasma, seg=10); t0 = T06_leak + 0.25 + 0.22 * i + 0.05 * k
        show(d, t0, T07); travel(d, [(t0, (x, 0.15, ZL - RL * 0.6)), (t0 + 0.9, (x + 0.15 * (i - 1.5), 0.15, ZL - RL - 0.75))])
lv = level_box('LVL_leak', ZL - RL - 1.0); lv.location.x = XL; water_body('LEAK_pool', [(XL - 4, ZL - RL - 1.0), (XL - 4, ZL - RL - 0.25), (XL + 4, ZL - RL - 0.25), (XL + 4, ZL - RL - 1.0)], 0.0, 0.6, M_plasma, lv)
level(lv, [(T06_leak + 0.3, ZL - RL - 1.0), (T07, ZL - RL - 0.55)])

# ================================================================ TANK set: bak mandi, larvae, drain, lid
M_tile = new_mat('tile', (0.62, 0.80, 0.86), 0.3, spec=0.5)
for nm, x0, x1, y0, y1, z0, z1 in (('TANK_floor', -1.0, 1.0, 0.0, 1.2, 0.0, 0.1), ('TANK_l', -1.0, -0.9, 0.0, 1.2, 0.1, 1.3),
                                   ('TANK_r', 0.9, 1.0, 0.0, 1.2, 0.1, 1.3), ('TANK_back', -0.9, 0.9, 1.1, 1.2, 0.1, 1.3)):
    box(nm, XT + x0, XT + x1, y0, y1, z0, z1, M_tile)
M_water = water_material('tank_water', (0.25, 0.60, 0.85), 0.55)
lt = level_box('LVL_tank', 1.15); lt.location.x = XT; water_body('TANK_water', [(XT - 0.9, 0.1), (XT - 0.9, 1.3), (XT + 0.9, 1.3), (XT + 0.9, 0.1)], 0.005, 1.1, M_water, lt)
level(lt, [(T09_drain, 1.15), (T09_drain + 1.0, 0.14)])
M_larva = new_mat('larva', (0.15, 0.12, 0.10), 0.7)
lar = particles('TANK_larva', 9, (XT - 0.7, 0.15, 0.5), (XT + 0.7, 0.4, 1.05), 0.03, M_larva, T09 - 0.3, T09_drain + 0.6, stagger=0.2)
lid = box('TANK_lid', -1.05, 1.05, -0.05, 1.25, 0.0, 0.08, M_tile)
travel(lid, [(0.0, (XT + 3.0, 0.6, 1.3)), (T09_close, (XT + 3.0, 0.6, 1.3)), (T09_close + 0.6, (XT, 0.6, 1.3))])

# ================================================================ HUD
go = stage_meter('stage', ['DEMAM', 'TROMBOSIT', 'KRITIS', 'SYOK'], sy=0.13, t0=T03, t1=T08 - 0.1)
go(1, T04); go(2, T05_crit); go(3, T07_drop)
hud_label('day', [('GIGITAN SIANG HARI', 0.024, M_white)], 0.5, 0.16, T02_day, T03 - 0.25)
hud_label('fever', [('DEMAM TINGGI', 0.026, M_white)], 0.5, 0.215, T03_fever, T04 - 0.25, plate=M_redplate)
hud_label('plt', [('TROMBOSIT TURUN', 0.026, M_white)], 0.5, 0.215, T04_down - 0.2, T05 - 0.25, plate=M_redplate)
hud_label('trap', [('DEMAM TURUN', 0.024, M_white), ('BUKAN BERARTI SEMBUH', 0.018, M_yellow)], 0.5, 0.225, T05_ok, T06 - 0.25)
hud_label('leak', [('PLASMA BOCOR', 0.026, M_white)], 0.5, 0.215, T06_leak, T07 - 0.25, plate=M_redplate)
hud_label('shock', [('SYOK', 0.040, M_white)], 0.5, 0.22, T07_shock, T07_icu - 0.25, plate=M_redplate)
hud_label('icu', [('RUANG INTENSIF', 0.024, M_white)], 0.5, 0.22, T07_icu, T08 - 0.25)
ecg('ecg', 0.5, 0.30, 0.78, 0.035, T07, T07_icu + 0.4, bpm=135, t_hide=T08 - 0.05)
blackout(T07_life - 0.2, T07_life + 0.4, alpha=0.55, t_off=T07_icu)
hud_label('drain', [('KURAS', 0.026, M_white)], 0.30, 0.215, T09_drain, T09_end + 0.1, plate=M_greenplate)
hud_label('close', [('TUTUP', 0.026, M_white)], 0.70, 0.215, T09_close, T09_end + 0.1, plate=M_greenplate)
blackout(T09_end + 0.1, T09_end + 0.5, alpha=0.88)
M_cool = new_mat('cool_text', (0.45, 0.80, 1.0), 0.5, emit=1.4)
hud_label('card', [('WASPADA SAAT DEMAM TURUN', 0.022, M_yellow), ('sakit perut hebat  ·  muntah terus', 0.015, M_white),
                   ('gusi / hidung berdarah  ·  lemas, gelisah', 0.015, M_white), ('SEGERA KE IGD', 0.026, M_white),
                   ('3M PLUS: KURAS · TUTUP · DAUR ULANG', 0.016, M_cool)], 0.5, 0.36, T09_end + 0.3)
hud_label('note', [('Kisah ilustrasi. Biaya berbeda tiap rumah sakit dan tingkat keparahan.', 0.012, M_white),
                   ('Edukasi umum, bukan pengganti dokter.  Sumber: WHO, Kemenkes RI', 0.012, M_white)], 0.5, 0.52, T09_end + 0.5)
hud_finish()

# ================================================================ camera: hard cuts between sets
P_BILL = frame(90, 4, 4.2, (XB, 0, 1.30), sy=0.50); P_BILL_IN = frame(90, 3, 3.6, (XB, 0, 1.45), sy=0.50)
P_CHILD = frame(90, 3, 2.0, (XB, 0.45, 0.92), sy=0.45)
P_BITE = frame(90, 4, 4.0, (XM, -0.2, 0.15), sy=0.455)
P_BLOOD = frame(90, 3, 4.4, (XD, 0.3, ZB), sy=0.47); P_BLOOD_IN = frame(90, 3, 3.4, (XD, 0.3, ZB), sy=0.47)
P_LEAK = frame(90, 3, 4.6, (XL, 0.3, ZL - 0.45), sy=0.48)
P_TANK = frame(90, 10, 3.8, (XT, 0.3, 0.75), sy=0.48)
shot(0.0, T02, P_BILL, end=P_BILL_IN, cut=True)
shot(T02, T03, P_BITE, end=push(P_BITE, 0.08), cut=True)
shot(T03, T05, P_BLOOD, end=P_BLOOD_IN, cut=True)
shot(T05, T06, P_CHILD, end=push(P_CHILD, 0.05), cut=True)
shot(T06, T07, P_LEAK, end=push(P_LEAK, 0.06), cut=True)
shot(T07, T08, P_CHILD, end=push(P_CHILD, 0.08), cut=True)
shot(T08, T09, P_BILL, end=push(P_BILL, 0.05), cut=True)
shot(T09, DUR, P_TANK, end=push(P_TANK, 0.04), cut=True)
if MODE == 'none':
    for nm, pose_, p in (('family heads', P_BILL, (XB, 0.7, 1.8)), ('feet', P_BILL, (XB, 0.7, 0.0)), ('bill top', P_BILL, (XB, -0.35, BILL_AT[2] + 1.25)),
                         ('bill bottom', P_BILL, (XB, -0.35, BILL_AT[2])), ('piggy', P_BILL, (XB + 0.55, -0.9, 0.98)), ('mosquito land', P_BITE, (XM + 0.15, -0.5, 0.72)), ('child head', P_CHILD, AC['brain']),
                         ('child feet', P_CHILD, (XB, 0.45, 0.0)), ('care ring', P_CHILD, (XB, 0.45, 0.75)), ('mosquito air', P_BITE, (XM - 3.0, -0.5, 2.0)), ('skin', P_BITE, (XM, 0, 0)),
                         ('capillary', P_BITE, (XM, 0, -0.71)), ('wing tip', P_BITE, (XM + 0.15, -0.5, 1.05)), ('blood top', P_BLOOD, (XD, 0, ZB + RB + 0.14)), ('blood floor', P_BLOOD, (XD, 0, ZB - RB - 0.14)),
                         ('leak top', P_LEAK, (XL, 0, ZL + RL + 0.1)), ('pool bottom', P_LEAK, (XL, 0, ZL - RL - 1.0)), ('tank top', P_TANK, (XT, 0, 1.38)),
                         ('tank floor', P_TANK, (XT, 0, 0.0))):
        print(f'{nm:14s} on screen (x, y):', project(pose_, p))
render_main()
