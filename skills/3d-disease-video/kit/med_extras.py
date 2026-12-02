"""med_extras.py (med kit v0.1) - medical / anatomy helpers for disease cause-and-effect shorts.

Runs on top of the 3D engineering video kit (explainer_kit.py + scene_extras.py, kit v1.1, Blender 5.3 as the bpy module).
exec() it right after those two, in the scene script:

    exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
    exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())
    exec(open(os.path.join(HERE, 'med_extras.py'), encoding='utf8').read())

It is a JOB FILE: copy it into the job folder next to the scene script and send it to the sandbox / GPU box together with
job.env, the scene, script.txt and keywords.txt (the box fetches only the engineering kit from GitHub).

Groups (one line each; `grep -n "^def " med_extras.py` for arguments):
  World and light ........ studio_world, area, rim_lights, hud_finish
  Screen-fixed (HUD) ..... hud_pos, hud_size, hud_label, stage_meter, ecg, blackout
  World tags / framing ... tag, frame
  Body level ............. body_ghost (+ ORGAN_AT anchors), hotspot
  Organ level ............ organ('heart'|'brain'|'lung'|'kidney'|'liver'|'stomach'|'pancreas'|'eye')
  Vessel / tissue level .. half_tube, artery, lumen_lanes, plaque, clot, rbc_flow, pileup, burst
  Cell / microbe level ... cell, virus, bacterium, particles, swarm, drift
  Change over time ....... sicken, glow, rescale, beat, bake, bake_input

Conventions are the kit's: metres, the cut face is the plane y = 0, the camera looks along +Y, Z is up.
A person built with body_ghost() faces the camera, so the person's LEFT side is on screen RIGHT (+X).
Names: BODY_, ORG_, VES_, CELL_, MIC_, HUD_ prefixes, so the scan reports stay readable.
This file has not been rendered yet in a finished production: preview every helper on CPU before the GPU (GUIDE section 2).
"""
PI = math.pi

# ================================================================ palette (stylised, not photographic: no gore)
M_tissue = new_mat('tissue', (0.86, 0.42, 0.40), 0.55, spec=0.4)             # healthy organ surface
M_tissue_in = new_mat('tissue_inner', (0.62, 0.16, 0.18), 0.60)              # cut face of an organ
M_vessel = new_mat('vessel', (0.78, 0.18, 0.18), 0.45, spec=0.5)             # artery wall, outside
M_vessel_in = new_mat('vessel_inner', (0.96, 0.66, 0.60), 0.50)              # artery lining, seen through the cut
M_vein = new_mat('vein', (0.22, 0.30, 0.70), 0.45, spec=0.5)
M_rbc = new_mat('rbc', (0.82, 0.05, 0.06), 0.40, emit=0.25)                  # red blood cells
M_wbc = new_mat('wbc', (0.95, 0.95, 0.98), 0.40, emit=0.30)                  # white blood cells
M_plaque = new_mat('plaque', (0.97, 0.80, 0.36), 0.60, emit=0.12)            # fatty plaque / cholesterol
M_clot = new_mat('clot', (0.30, 0.02, 0.04), 0.80)
M_dead = new_mat('necrotic', (0.32, 0.26, 0.24), 0.90)                       # dead or scarred tissue
M_scar = new_mat('scar', (0.85, 0.80, 0.72), 0.85)                           # fibrosis
M_bone = new_mat('bone', (0.93, 0.90, 0.81), 0.60)
M_nerve = new_mat('nerve', (1.00, 0.85, 0.45), 0.50, emit=0.6)
M_virus = new_mat('virus', (0.35, 0.85, 0.30), 0.50, emit=0.5)
M_bact = new_mat('bacteria', (0.62, 0.36, 0.90), 0.50, emit=0.4)
M_parasite = new_mat('parasite', (0.95, 0.55, 0.15), 0.50, emit=0.4)
M_tumor = new_mat('tumor', (0.55, 0.30, 0.55), 0.70, emit=0.15)
M_sugar = new_mat('glucose', (1.00, 1.00, 1.00), 0.30, emit=0.8)
M_toxin = new_mat('toxin', (0.55, 0.95, 0.20), 0.40, emit=1.0)
M_smoke = new_mat('smoke', (0.25, 0.24, 0.22), 0.90, alpha=0.55)
M_good = new_mat('glow_good', (0.30, 0.85, 1.00), 0.50, emit=1.6)            # healthy / protective
M_warn = new_mat('glow_warn', (1.00, 0.60, 0.05), 0.50, emit=1.6)
M_bad = new_mat('glow_bad', (1.00, 0.10, 0.06), 0.50, emit=1.8)              # danger, keep emission <= ~2.5 (clipping)
M_redplate = new_mat('red_plate', (0.55, 0.03, 0.03), 0.60)
M_greenplate = new_mat('green_plate', (0.03, 0.35, 0.18), 0.60)
M_ghost = new_mat('ghost_body', (0.25, 0.65, 1.00), 0.30, emit=0.35, alpha=0.22)   # hologram body shell
M_black = new_mat('hud_black', (0.0, 0.0, 0.0), 1.0, alpha=0.0)

STAGE_COLORS = [(0.20, 0.80, 0.35), (0.85, 0.85, 0.15), (1.00, 0.60, 0.05), (1.00, 0.30, 0.05), (0.90, 0.05, 0.05)]

# ================================================================ world and light
def studio_world(top=(0.06, 0.09, 0.16), bottom=(0.01, 0.015, 0.03), floor=(0.01, 0.012, 0.02), sun_energy=0.8):
    """Dark clinical studio instead of the kit's sky: recolours the sky ramp, removes the clouds and darkens the ground colour."""
    sky.color_ramp.elements[0].color = (*top, 1); sky.color_ramp.elements[1].color = (*bottom, 1)
    cramp.color_ramp.elements[1].color = (0, 0, 0, 1)                           # cloud mask -> 0 everywhere
    mixg.inputs[7].default_value = (*floor, 1)                                  # colour below the horizon
    sun_d.energy = sun_energy

def area(name, loc, target, size, watts, color=(1, 1, 1)):
    """Area light at loc aimed at target (from video #3)."""
    d = bpy.data.lights.new(name, 'AREA'); d.size = size; d.energy = watts; d.color = color
    o = bpy.data.objects.new(name, d); col.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

def rim_lights(target, dist=6.0, watts=300, cool=(0.55, 0.75, 1.0), warm=(1.0, 0.75, 0.6)):
    """Key from the front left (warm) and a cool rim from behind right: organs read as 3D on a dark background."""
    tx, ty, tz = target
    return (area('LGT_key_area', (tx - dist * 0.6, ty - dist, tz + dist * 0.5), target, dist * 0.6, watts, warm),
            area('LGT_rim', (tx + dist * 0.7, ty + dist * 0.8, tz + dist * 0.4), target, dist * 0.5, watts * 1.3, cool))

# ================================================================ screen-fixed objects (children of the camera)
HD = 1.25                                                                     # depth in front of the lens
def hud_pos(sx, sy, depth=HD):
    """Camera-local position of screen fraction (sx from left, sy from top) at a depth."""
    return ((sx - 0.5) * ASPECT * depth, (0.5 - sy) * depth, -depth)
def hud_size(pct):
    """Text size argument that gives capital letters pct (fraction of screen height) tall on the HUD."""
    return pct * HD / (TEXT_SCALE * 0.73)

def hud_label(name, lines, sx, sy, t0, t1=None, plate=None, dur=0.28, out=0.2):
    """Tag fixed to the screen. lines: [(text, cap height as a fraction of screen height, material), ...]."""
    if isinstance(lines, str): lines = [(lines, 0.026, M_white)]
    r = label('HUD_' + name, [(b, hud_size(p), m) for b, p, m in lines], pos=(0, 0, 0), billboard=False, plate=plate)
    r.parent = cam; r.location = hud_pos(sx, sy); r.rotation_euler = (0, 0, 0); pop(r, t0, dur=dur)
    if t1 is not None: vanish(r, t1, out)
    return r

def stage_meter(name, labels, sx=0.5, sy=0.15, w=0.78, t0=0.0, t1=None, colors=None):
    """Row of coloured stage blocks (green -> red) at the top strip of the screen, with a marker.
    Returns go(k, t): moves the marker to stage k (0-based) at time t (0.35 s ease). Keep labels <= 9 characters."""
    n = len(labels)
    if colors is None: colors = [STAGE_COLORS[min(round(i * 4 / max(1, n - 1)), 4)] for i in range(n)]
    root = empty('HUD_' + name, hud_pos(sx, sy), parent=cam)
    W = w * ASPECT * HD; seg = W / n; hgt = 0.018 * HD; gap = seg * 0.06
    xs = [-W / 2 + seg * (i + 0.5) for i in range(n)]
    for i, (lb, c) in enumerate(zip(labels, colors)):
        mm = new_mat(f'{name}_seg{i}', c, 0.5, emit=1.2)
        box(f'HUD_{name}_seg{i}', xs[i] - seg / 2 + gap, xs[i] + seg / 2 - gap, -hgt / 2, hgt / 2, -0.004, 0.0, mm, origin='center', parent=root)
        text(f'HUD_{name}_lab{i}', lb, (xs[i], hgt * 1.6, 0.002), hud_size(0.0125), M_white, parent=root, rot=(0, 0, 0))
    mk = box(f'HUD_{name}_marker', -seg * 0.12, seg * 0.12, -seg * 0.12, seg * 0.12, 0.0, 0.004, M_white, origin='center', parent=root)
    mk.rotation_euler = (0, 0, PI / 4); mk.location = (xs[0], -hgt * 1.5, 0.002)
    pop(root, t0)
    if t1 is not None: vanish(root, t1)
    cur = [0]; key(mk, 'location', 0.0, (xs[0], -hgt * 1.5, 0.002), ip='SINE', ease='EASE_IN_OUT')
    def go(k, t):
        """Marker leaves the current stage at t and lands on stage k at t + 0.35. Call in time order."""
        key(mk, 'location', t, (xs[cur[0]], -hgt * 1.5, 0.002), ip='SINE', ease='EASE_IN_OUT')
        key(mk, 'location', t + 0.35, (xs[k], -hgt * 1.5, 0.002), ip='SINE', ease='EASE_IN_OUT'); cur[0] = k
    return go

def ecg(name, sx, sy, w, h, t0, t1, bpm=75, vf_at=None, flat_at=None, t_hide=None, m=None):
    """Heart-monitor trace fixed to the screen, drawn left to right between t0 and t1 (x = time).
    Normal beats at bpm; chaotic quivering from vf_at; a flat line from flat_at. Width w and height h are screen fractions."""
    m = m or new_mat(f'{name}_trace', (0.25, 1.0, 0.45), 0.5, emit=2.0)
    W = w * ASPECT * HD; H = h * HD; per = 60.0 / bpm; dt = 1.0 / 60.0; pts = []
    def y(t):
        if flat_at is not None and t >= flat_at: return 0.0
        if vf_at is not None and t >= vf_at:
            return 0.35 * math.sin(2 * PI * 5.3 * t) * (0.6 + 0.4 * math.sin(2 * PI * 0.9 * t))
        u = (t - t0) % per                                                      # seconds into this beat
        v = 0.08 * math.exp(-((u - 0.10) / 0.03) ** 2)                          # P
        v += -0.12 * math.exp(-((u - 0.18) / 0.008) ** 2) + 1.0 * math.exp(-((u - 0.20) / 0.010) ** 2) - 0.25 * math.exp(-((u - 0.22) / 0.010) ** 2)  # QRS
        v += 0.18 * math.exp(-((u - 0.42) / 0.05) ** 2)                         # T
        return v
    t = t0
    while t <= t1 + 1e-6:
        pts.append(((t - t0) / (t1 - t0) * W - W / 2, y(t) * H * 0.5, 0.0)); t += dt
    root = empty('HUD_' + name, hud_pos(sx, sy), parent=cam)
    o = tube('HUD_' + name + '_line', pts, 0.0022 * HD, m, parent=root, res=2)
    extend(o, t0, t1)
    if t_hide is not None: key(o, 'scale', t_hide, Z, ip='CONSTANT')
    return o

def blackout(t0, t1, alpha=0.88, t_off=None):
    """Screen-fixed black sheet that fades in (end of the story / death beat), behind the HUD labels."""
    m = new_mat('hud_blackout', (0.0, 0.0, 0.0), 1.0, alpha=0.0)
    d = HD * 1.6; s = box('HUD_blackout', -ASPECT * d, ASPECT * d, -d, d, -0.001, 0.0, m, origin='center', parent=cam)
    s.location = (0, 0, -d)
    tint(m, [(0.0, (0, 0, 0), 0.0), (t0, (0, 0, 0), 0.0), (t1, (0, 0, 0), alpha)] + ([(t_off, (0, 0, 0), alpha), (t_off + 0.4, (0, 0, 0), 0.0)] if t_off else []))
    return s

def hud_finish():
    """Call once before render_main(): screen-fixed objects cast no shadows and are not reflected."""
    for o in bpy.data.objects:
        if o.name.startswith('HUD_'): o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False

# ================================================================ world tags and framing (from video #3)
def tag(name, lines, pos, t0, t1=None, red=False, d=12.5):
    """World tag that faces the camera. Line sizes are capital heights in % of the screen height when seen from distance d."""
    if isinstance(lines, str): lines = [(lines, 2.0, M_white)]
    lines = [(b, pct / 100.0 * d / (TEXT_SCALE * 0.73), m) for b, pct, m in lines]
    r = label(name, lines, pos=pos, billboard=True, plate=M_redplate if red else None); pop(r, t0)
    if t1 is not None: vanish(r, t1)
    return r

def frame(az, el, d, focus, sy=0.45, sx=0.5):
    """Orbit pose with `focus` at screen fraction (sx, sy) instead of the centre: keeps the top strip free for the HUD."""
    c, g = orbit(az, el, d, focus); f = (Vector(g) - Vector(c)).normalized(); r = f.cross(Vector((0, 0, 1))).normalized(); u = r.cross(f)
    sh = u * ((sy - 0.5) * d) + r * ((0.5 - sx) * ASPECT * d)
    return (tuple(Vector(c) + sh), tuple(Vector(g) + sh))

# ================================================================ body level
ORGAN_AT = {                                   # body_ghost() local anchors at h = 1.8 (x: + is the person's LEFT = screen right)
    'brain': (0.0, 0.0, 1.66), 'eye': (0.04, -0.10, 1.63), 'throat': (0.0, -0.02, 1.46), 'heart': (0.04, -0.02, 1.30),
    'lung_l': (0.09, 0.0, 1.32), 'lung_r': (-0.09, 0.0, 1.32), 'liver': (-0.08, -0.02, 1.15), 'stomach': (0.07, -0.03, 1.13),
    'pancreas': (0.02, 0.0, 1.07), 'kidney_l': (0.08, 0.05, 1.04), 'kidney_r': (-0.08, 0.05, 1.03), 'intestine': (0.0, -0.03, 0.97),
    'bladder': (0.0, -0.03, 0.86), 'knee_l': (0.11, 0.0, 0.48), 'foot_l': (0.12, -0.04, 0.05), 'foot_r': (-0.12, -0.04, 0.05)}

def body_ghost(name, loc=(0, 0, 0), h=1.8, m=None):
    """Translucent hologram person (no face, no skin detail) facing the camera. Returns (root, anchors) where anchors maps
    ORGAN_AT names to world points: aim hotspots and camera pushes at them."""
    m = m or M_ghost; k = h / 1.8; root = empty('BODY_' + name, loc)
    sphere(f'BODY_{name}_head', (0, 0, 1.63), 0.115, m, sz=1.18, seg=20, parent=root)
    cyl(f'BODY_{name}_neck', (0, 0, 1.44), 0.05, 0.10, m, seg=14, parent=root, smooth=True)
    sphere(f'BODY_{name}_torso', (0, 0, 1.20), 0.20, m, sx=1.05, sy=0.62, sz=1.45, seg=24, parent=root)
    sphere(f'BODY_{name}_pelvis', (0, 0, 0.92), 0.17, m, sx=1.05, sy=0.66, sz=0.70, seg=20, parent=root)
    for sg in (-1, 1):
        tube(f'BODY_{name}_arm', smooth_path([(sg * 0.235, 0, 1.40), (sg * 0.29, 0, 1.13), (sg * 0.32, -0.03, 0.88)], 6), 0.043, m, parent=root, res=4)
        sphere(f'BODY_{name}_hand', (sg * 0.325, -0.035, 0.84), 0.045, m, sz=1.4, seg=12, parent=root)
        tube(f'BODY_{name}_leg', smooth_path([(sg * 0.10, 0, 0.90), (sg * 0.11, 0, 0.48), (sg * 0.12, 0, 0.07)], 6), 0.062, m, parent=root, res=4)
        sphere(f'BODY_{name}_foot', (sg * 0.12, -0.06, 0.03), 0.05, m, sx=0.9, sy=1.9, sz=0.6, seg=12, parent=root)
    root.scale = (k, k, k)
    anchors = {n: (loc[0] + p[0] * k, loc[1] + p[1] * k, loc[2] + p[2] * k) for n, p in ORGAN_AT.items()}
    return root, anchors

def hotspot(name, pos, r, t0, t1=None, m=None, beat_period=0.6):
    """Glowing sphere inside the ghost body that marks where the disease is; pulses from t0 (to t1 or the end)."""
    o = sphere('BODY_hot_' + name, pos, r, m or M_bad, seg=16); o.visible_shadow = False
    pop(o, t0); pulse(o, t0 + 0.3, (t1 or DUR) - 0.05, period=beat_period, amp=0.22, ip='BEZIER')
    if t1 is not None: vanish(o, t1)
    return o

# ================================================================ organ level (stylised, readable silhouettes)
def _bevel(o, w=0.05, segs=3):
    mod = o.modifiers.new('bevel', 'BEVEL'); mod.width = w; mod.segments = segs
    try:
        for p in o.data.polygons: p.use_smooth = True
    except Exception as ex: print('smooth shading skipped:', ex)
    return o

def _wrinkle(o, strength=0.035, scale=0.10, levels=1):
    """Subdivide + cloud displacement: brain folds, bumpy tumour, cirrhotic liver."""
    sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = levels; sub.render_levels = levels
    try:
        tx = bpy.data.textures.new(o.name + '_tx', 'CLOUDS'); tx.noise_scale = scale
        d = o.modifiers.new('wrinkle', 'DISPLACE'); d.texture = tx; d.strength = strength; return d
    except Exception as ex:                                                     # legacy textures missing in this Blender build
        print('wrinkle skipped:', ex); return None

def organ(kind, name, loc, size=1.0, m=None, m_cut=None):
    """Stylised organ about 1 m across at size 1 (the camera distance sets the apparent size). Facing the camera (-Y).
    Returns (root, parts): parts holds the named pieces to tint, beat, shrink or crack. Material defaults to M_tissue."""
    m = m or M_tissue; m_cut = m_cut or M_tissue_in; R = 'ORG_' + name; root = empty(R, loc); P = {}
    if kind == 'heart':
        P['ventricles'] = sphere(R + '_vent', (0.0, 0.0, -0.05), 0.46, m, sx=0.95, sy=0.80, sz=1.0, seg=28, parent=root)
        P['apex'] = cyl(R + '_apex', (0.08, 0.0, -0.20), 0.04, 0.48, m, seg=28, r2=0.40, down=True, parent=root, smooth=True); P['apex'].rotation_euler = (0, math.radians(-18), 0)
        P['atrium_r'] = sphere(R + '_atr', (-0.27, 0.02, 0.36), 0.25, m, seg=20, parent=root)
        P['atrium_l'] = sphere(R + '_atl', (0.25, 0.06, 0.38), 0.23, m, seg=20, parent=root)
        P['aorta'] = tube(R + '_aorta', smooth_path([(0.02, 0.02, 0.35), (0.02, 0.02, 0.85), (-0.22, 0.04, 1.02), (-0.46, 0.06, 0.80)], 8), 0.11, M_vessel, parent=root, res=8)
        P['pulmonary'] = tube(R + '_pulm', smooth_path([(-0.08, -0.12, 0.30), (0.05, -0.16, 0.70), (0.38, -0.08, 0.86)], 8), 0.09, M_vein, parent=root, res=8)
        P['coronary_l'] = tube(R + '_cor_l', smooth_path([(0.0, -0.40, 0.30), (0.10, -0.45, 0.05), (0.18, -0.38, -0.30), (0.12, -0.24, -0.55)], 8), 0.028, M_vessel, parent=root, res=5)
        P['coronary_r'] = tube(R + '_cor_r', smooth_path([(-0.06, -0.40, 0.30), (-0.30, -0.34, 0.10), (-0.40, -0.20, -0.20)], 8), 0.026, M_vessel, parent=root, res=5)
    elif kind == 'brain':
        for sg, nm in ((-1, 'hemi_r'), (1, 'hemi_l')):
            P[nm] = sphere(f'{R}_{nm}', (sg * 0.25, 0.0, 0.0), 0.42, m, sx=0.68, sy=1.15, sz=0.78, seg=32, parent=root); _wrinkle(P[nm], 0.04, 0.09)
        P['cerebellum'] = sphere(R + '_cereb', (0.0, 0.38, -0.36), 0.28, m, sx=1.25, sy=0.8, sz=0.6, seg=24, parent=root); _wrinkle(P['cerebellum'], 0.02, 0.05)
        P['stem'] = cyl(R + '_stem', (0.0, 0.18, -0.30), 0.09, 0.45, m, seg=16, down=True, parent=root, smooth=True)
    elif kind == 'lung':
        for sg, nm in ((-1, 'lung_r'), (1, 'lung_l')):
            P[nm] = sphere(f'{R}_{nm}', (sg * 0.34, 0.0, -0.10), 0.50, m, sx=0.58, sy=0.55, sz=1.05, seg=28, parent=root)
        P['trachea'] = tube(R + '_trachea', [(0, 0, 0.90), (0, 0, 0.42)], 0.07, M_bone, parent=root, res=8)
        for sg in (-1, 1):
            tube(f'{R}_bronchus', smooth_path([(0, 0, 0.42), (sg * 0.15, -0.02, 0.30), (sg * 0.30, -0.05, 0.10)], 6), 0.045, M_bone, parent=root, res=6)
    elif kind == 'kidney':
        for sg, nm in ((-1, 'kidney_r'), (1, 'kidney_l')):
            k_ = sphere(f'{R}_{nm}', (sg * 0.42, 0.0, 0.0), 0.36, m, sx=0.62, sy=0.45, sz=1.0, seg=24, parent=root); P[nm] = k_
            sphere(f'{R}_{nm}_hilum', (sg * 0.26, -0.03, 0.0), 0.10, m_cut, sz=1.4, seg=12, parent=root)
            tube(f'{R}_{nm}_ureter', smooth_path([(sg * 0.26, -0.03, -0.05), (sg * 0.20, -0.04, -0.45), (sg * 0.08, -0.04, -0.85)], 6), 0.03, M_vessel_in, parent=root, res=5)
    elif kind == 'liver':
        P['liver'] = _bevel(prism(R + '_liver', [(-0.75, -0.20), (0.62, 0.12), (0.58, 0.30), (0.05, 0.42), (-0.60, 0.40), (-0.80, 0.18)], -0.24, 0.24, m, parent=root), 0.10, 4)
        P['gallbladder'] = sphere(R + '_gb', (-0.18, -0.20, -0.12), 0.10, new_mat('gall', (0.35, 0.60, 0.25), 0.5), sz=1.6, seg=12, parent=root)
    elif kind == 'stomach':
        P['stomach'] = tube(R + '_stomach', smooth_path([(-0.10, 0, 0.60), (-0.05, 0, 0.30), (0.20, 0, 0.05), (0.15, 0, -0.30), (-0.20, 0, -0.38), (-0.45, 0, -0.20)], 10), 0.24, m, parent=root, res=10)
    elif kind == 'pancreas':
        P['pancreas'] = tube(R + '_pancreas', smooth_path([(-0.55, 0, -0.05), (-0.15, 0, 0.05), (0.25, 0, 0.10), (0.60, 0, 0.18)], 8), 0.12, new_mat('pancreas', (0.95, 0.72, 0.50), 0.6), parent=root, res=8)
    elif kind == 'eye':
        P['eyeball'] = sphere(R + '_ball', (0, 0, 0), 0.45, new_mat('sclera', (0.96, 0.95, 0.93), 0.3), seg=32, parent=root)
        P['iris'] = cyl(R + '_iris', (0, -0.41, 0), 0.20, 0.06, new_mat('iris', (0.35, 0.22, 0.12), 0.4), seg=32, parent=root); P['iris'].rotation_euler = (PI / 2, 0, 0)
        P['pupil'] = cyl(R + '_pupil', (0, -0.445, 0), 0.09, 0.02, M_plate, seg=24, parent=root); P['pupil'].rotation_euler = (PI / 2, 0, 0)
        P['retina'] = sphere(R + '_retina', (0, 0.02, 0), 0.43, M_vessel_in, seg=24, parent=root)
    else:
        raise ValueError('organ kind: heart | brain | lung | kidney | liver | stomach | pancreas | eye')
    root.scale = (size, size, size)
    return root, P

# ================================================================ vessel / tissue level (the "cut-away" of the series)
def half_tube(name, x0, x1, zc, r_in, r_out, m_out, m_in, seg=24, parent=None):
    """Straight tube along X cut open by the plane y = 0: only the back half (y >= 0) exists, so the lumen is visible.
    Outer skin, inner lining (material slot 2), end caps and the cut rims are all quads."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); ring = []
    for i in range(seg + 1):
        a = -PI / 2 + PI * i / seg; c, s = math.cos(a), math.sin(a)
        ring.append([(bm.verts.new((x, r * c, zc + r * s))) for x in (x0, x1) for r in (r_out, r_in)])   # [x0 out, x0 in, x1 out, x1 in]
    for i in range(seg):
        a, b = ring[i], ring[i + 1]
        bm.faces.new((a[0], a[2], b[2], b[0]))                                     # outer
        f = bm.faces.new((a[1], b[1], b[3], a[3])); f.material_index = 1          # inner lining
        bm.faces.new((a[0], b[0], b[1], a[1])); bm.faces.new((a[2], a[3], b[3], b[2]))   # end caps
    for r_ in (ring[0], ring[-1]): bm.faces.new((r_[0], r_[1], r_[3], r_[2]))      # rims on the cut plane
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me), m_out, parent); o.data.materials.append(m_in); return o

def artery(name, x0, x1, zc=0.0, r_in=0.55, wall=0.14, m=None, m_in=None):
    """Cut-open artery along X at height zc. Returns the wall object. Blood, plaque and clots go inside (0 < y < r_in)."""
    return half_tube('VES_' + name, x0, x1, zc, r_in, r_in + wall, m or M_vessel, m_in or M_vessel_in, seg=28)

def _mound(x, xc, half, h):
    u = (x - xc) / half
    return 0.0 if abs(u) >= 1 else h * (0.5 + 0.5 * math.cos(PI * u))

def lumen_lanes(x0, x1, zc, r_in, n=3, mound=None, y=None, steps=28):
    """n flow paths (polylines) through the lumen. mound=(x_centre, half_length, height) squeezes them over a plaque on the floor."""
    y = r_in * 0.32 if y is None else y; out = []
    for j in range(n):
        f = (j + 1) / (n + 1); pts = []
        for i in range(steps + 1):
            x = x0 + (x1 - x0) * i / steps; lo = zc - r_in * 0.86 + (_mound(x, *mound) if mound else 0.0); hi = zc + r_in * 0.86
            pts.append((x, y, lo + f * (hi - lo)))
        out.append(pts)
    return out

def plaque(name, xc, zc, r_in, half, height, t0, t1, m=None, steps=None):
    """Fatty plaque on the floor of the lumen, seen in section. Grows from nothing between t0 and t1,
    or through steps=[(t, fraction_of_height), ...]. Returns the object (origin on the floor, scale z = growth)."""
    base = zc - r_in * 0.97; pts = [(xc - half + 2 * half * i / 24, base + _mound(xc - half + 2 * half * i / 24, xc, half, height)) for i in range(25)]
    pts = [(xc - half, base - 0.05)] + pts + [(xc + half, base - 0.05)]
    o = prismp('VES_plaque_' + name, pts, -0.012, r_in * 0.95, m or M_plaque, pivot=(xc, base))
    if steps:
        hidden_until(o, steps[0][0])
        for t, k in steps: key(o, 'scale', t, (1.0, 1.0, max(0.001, k)), ip='SINE', ease='EASE_IN_OUT')
    else:
        grow(o, t0, t1, axis=2)
    return o

def clot(name, pos, r, t0, t1, m=None, n=7, seed=3):
    """Blood clot: a lumpy dark cluster that grows from a point (on top of a plaque) between t0 and t1."""
    rnd = random.Random(seed); root = empty('VES_clot_' + name, pos)
    for i in range(n):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(0.0, 0.5), rnd.uniform(-0.6, 1))).normalized() * r * rnd.uniform(0.2, 0.7)
        sphere(f'VES_clot_{name}_{i}', tuple(d), r * rnd.uniform(0.45, 0.75), m or M_clot, seg=14, parent=root)
    s = (1.0, 1.0, 1.0); hidden_until(root, t0); key(root, 'scale', t0, Z); key(root, 'scale', t1, s, ip='SINE', ease='EASE_OUT')
    return root

def rbc_flow(name, pts, t0, t1, speed=1.6, gap=0.7, r=0.11, m=None):
    """Red-cell discs (flat toward the camera) that run along a polyline between t0 and t1 and loop; kit flow() logic."""
    P = [Vector(p) for p in pts]; seg = [(P[i + 1] - P[i]).length for i in range(len(P) - 1)]; Lt = sum(seg); per = Lt / speed; n = max(1, round(Lt / gap)); cells = []
    for k in range(n):
        d = sphere(f'VES_{name}', pts[0], r, m or M_rbc, sy=0.42, seg=14); d.rotation_euler = (0.25 * (k % 3), 0, 0.4 * k)
        show(d, t0, t1); cells.append(d); t = t0 - per * k / n
        while t < t1:
            acc = 0.0
            for i, p in enumerate(P):
                last = i == len(P) - 1
                key(d, 'location', t + acc / Lt * per - (0.004 if last else 0.0), tuple(p), ip='CONSTANT' if last else 'LINEAR')
                if i < len(seg): acc += seg[i]
            t += per
    return cells

def pileup(name, x_stop, zc, r_in, t0, t1, n=14, r=0.11, m=None, seed=5):
    """Cells jammed behind a blockage: discs pop in one by one upstream of x_stop between t0 and t1."""
    rnd = random.Random(seed); out = []
    for i in range(n):
        x = x_stop - r * 1.2 - (i // 4) * r * 1.9 - rnd.uniform(0, r * 0.5); z = zc + rnd.uniform(-0.6, 0.7) * r_in
        o = sphere(f'VES_{name}_jam', (x, r_in * rnd.uniform(0.2, 0.5), z), r, m or M_rbc, sy=0.42, seg=14); o.rotation_euler = (rnd.uniform(-0.6, 0.6), 0, rnd.uniform(0, PI))
        pop(o, t0 + (t1 - t0) * i / n); out.append(o)
    return out

def burst(name, pos, t, r=0.6, n=12, m=None, seed=7, dur=0.5):
    """Vessel rupture as stylised droplets that spread out from pos and stay (haemorrhagic stroke, aneurysm). No gore."""
    rnd = random.Random(seed); out = []
    for i in range(n):
        a = 2 * PI * i / n + rnd.uniform(-0.2, 0.2); d = Vector((math.cos(a), rnd.uniform(0, 0.3), math.sin(a))) * r * rnd.uniform(0.5, 1.0)
        o = sphere(f'VES_{name}_drop', pos, r * 0.12 * rnd.uniform(0.7, 1.3), m or M_rbc, seg=10); pop(o, t, dur=0.12)
        key(o, 'location', t, pos, ip='SINE', ease='EASE_OUT'); key(o, 'location', t + dur, tuple(Vector(pos) + d), ip='SINE', ease='EASE_OUT'); out.append(o)
    pool = sphere(f'VES_{name}_pool', pos, r * 0.75, m or M_rbc, sy=0.3, seg=20); grow(pool, t + 0.05, t + dur + 0.4, axis=0); return out + [pool]

# ================================================================ cell / microbe level
def cell(name, loc, r, m=None, m_nuc=None, parent=None):
    """Body cell: translucent membrane + nucleus. Returns the root."""
    root = empty('CELL_' + name, loc, parent=parent)
    sphere(f'CELL_{name}_mem', (0, 0, 0), r, m or new_mat('cell_mem', (0.95, 0.55, 0.60), 0.3, emit=0.2, alpha=0.45), seg=20, parent=root)
    sphere(f'CELL_{name}_nuc', (0, -r * 0.1, r * 0.1), r * 0.38, m_nuc or new_mat('cell_nuc', (0.45, 0.20, 0.55), 0.4, emit=0.3), seg=16, parent=root)
    return root

def _fib(n):
    g = PI * (3 - math.sqrt(5))
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n; rr = math.sqrt(1 - z * z); yield Vector((math.cos(g * i) * rr, math.sin(g * i) * rr, z))

def virus(name, loc, r=0.25, m=None, spikes=16, parent=None):
    """Sphere with knobbed spikes. Returns the root (scale it to show, pop, pulse)."""
    root = empty('MIC_' + name, loc, parent=parent); m = m or M_virus
    sphere(f'MIC_{name}_core', (0, 0, 0), r, m, seg=18, parent=root)
    for i, d in enumerate(_fib(spikes)):
        s = empty(f'MIC_{name}_sp{i}', tuple(d * r * 0.9), parent=root); s.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        cyl(f'MIC_{name}_st{i}', (0, 0, 0), r * 0.06, r * 0.45, m, seg=6, parent=s)
        sphere(f'MIC_{name}_kn{i}', (0, 0, r * 0.48), r * 0.11, m, seg=8, parent=s)
    return root

def bacterium(name, loc, length=0.5, r=0.11, m=None, angle=0.0, parent=None):
    """Rod-shaped bacterium (capsule) lying in the XZ plane at `angle` radians."""
    root = empty('MIC_' + name, loc, parent=parent); root.rotation_euler = (0, -angle, 0); m = m or M_bact; L = length - 2 * r
    c = cyl(f'MIC_{name}_body', (-L / 2, 0, 0), r, L, m, seg=14, parent=root, smooth=True); c.rotation_euler = (0, PI / 2, 0)
    for sx in (-L / 2, L / 2): sphere(f'MIC_{name}_cap', (sx, 0, 0), r, m, seg=14, parent=root)
    return root

def particles(name, n, lo, hi, r, m, t0, t1=None, shape='sphere', seed=9, stagger=0.8):
    """n small particles scattered in the box lo..hi (glucose cubes, cholesterol balls, smoke specks, toxins) that pop in over `stagger` s."""
    rnd = random.Random(seed); out = []
    for i in range(n):
        p = tuple(rnd.uniform(a, b) for a, b in zip(lo, hi))
        o = (box(f'{name}_{i}', p[0] - r, p[0] + r, p[1] - r, p[1] + r, p[2] - r, p[2] + r, m, origin='center') if shape == 'cube'
             else sphere(f'{name}_{i}', p, r, m, seg=10))
        o.rotation_euler = (rnd.uniform(0, PI), rnd.uniform(0, PI), 0); pop(o, t0 + stagger * i / n, dur=0.2)
        if t1 is not None: vanish(o, t1 + 0.2 * rnd.random())
        out.append(o)
    return out

def swarm(make, name, center, n, spread, t0, t1, seed=4, flat=True):
    """Infection spreading: n copies made by make(name, loc) pop in one after another between t0 and t1 around center."""
    rnd = random.Random(seed); out = []
    for i in range(n):
        d = Vector((rnd.uniform(-1, 1), 0 if flat else rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * spread * (0.25 + 0.75 * (i + 1) / n)
        o = make(f'{name}{i}', tuple(Vector(center) + d)); pop(o, t0 + (t1 - t0) * i / n); out.append(o)
    return out

def drift(o, t0, t1, amp=0.05, period=1.6, axis=2):
    """Slow bobbing (cells and microbes floating). Keys every half period with a sine ease."""
    base = list(o.location); t = t0; k = 0
    while t <= t1:
        v = list(base); v[axis] += amp * (1 if k % 2 else -1); key(o, 'location', t, tuple(v), ip='SINE', ease='EASE_IN_OUT'); t += period / 2; k += 1

# ================================================================ change over time
def sicken(m, t0, t1, color, emit_color=None):
    """Material turns from its current colour to `color` between t0 and t1 (healthy pink -> grey, yellow, dark)."""
    b = bsdf_of(m); c0 = tuple(b.inputs['Base Color'].default_value)
    key_input(b.inputs['Base Color'], t0, c0); key_input(b.inputs['Base Color'], t1, (*color, 1))
    if emit_color is not None:
        e0 = tuple(b.inputs['Emission Color'].default_value)
        key_input(b.inputs['Emission Color'], t0, e0); key_input(b.inputs['Emission Color'], t1, (*emit_color, 1))

def glow(m, pts, color=None):
    """Key the emission strength of a material: pts = [(t, strength), ...] (inflammation, warning, pain). Keep peaks under ~2.5."""
    b = bsdf_of(m)
    if color is not None: b.inputs['Emission Color'].default_value = (*color, 1)
    for t, v in pts: key_input(b.inputs['Emission Strength'], t, v)

def rescale(o, t0, t1, k, ip='SINE'):
    """Swell (k > 1, e.g. enlarged heart, fatty liver) or shrink (k < 1, atrophy, damaged kidney) between t0 and t1."""
    s = tuple(o.scale); key(o, 'scale', t0, s, ip=ip, ease='EASE_IN_OUT'); key(o, 'scale', t1, tuple(v * k for v in s), ip=ip, ease='EASE_IN_OUT')

def beat(o, t0, t1, bpm=72, amp=0.06, ip='BEZIER'):
    """Lub-dub heartbeat on an object's scale between t0 and t1. Raise bpm and amp for strain; stop calling it for arrest."""
    s = tuple(o.scale); per = 60.0 / bpm; t = t0
    while t + per <= t1 + 1e-6:
        for dt_, f in ((0.0, 1.0), (0.07, 1 + amp), (0.16, 1.0), (0.24, 1 + amp * 0.55), (0.36, 1.0)):
            key(o, 'scale', t + dt_ * min(1.0, per / 0.6), tuple(v * f for v in s), ip=ip)
        t += per
    key(o, 'scale', t1, s, ip=ip)

def bake(o, path, index, vals):
    """One linear key per frame on o.path[index]; vals[f - 1] is the value at frame f (from video #3)."""
    getattr(o, path)[index] = vals[0]; o.keyframe_insert(data_path=path, frame=1, index=index)
    fc = [c for c in fcurves_of(o) if c.data_path == path and c.array_index == index][0]
    kp = fc.keyframe_points; kp.clear(); kp.add(len(vals)); co = [0.0] * (2 * len(vals)); co[0::2] = range(1, len(vals) + 1); co[1::2] = vals
    kp.foreach_set('co', co); kp.foreach_set('interpolation', [1] * len(vals)); fc.update()

def bake_input(tree, sock, vals):
    """Same as bake(), for a node input (one value per frame)."""
    sock.default_value = vals[0]; sock.keyframe_insert('default_value', frame=1); path = sock.path_from_id('default_value')
    fc = [c for c in fcurves_of(tree) if c.data_path == path][0]
    kp = fc.keyframe_points; kp.clear(); kp.add(len(vals)); co = [0.0] * (2 * len(vals)); co[0::2] = range(1, len(vals) + 1); co[1::2] = vals
    kp.foreach_set('co', co); kp.foreach_set('interpolation', [1] * len(vals)); fc.update()
