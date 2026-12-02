"""story_extras.py (med kit v0.2) - flat "stickman story" look: white stick figures with poses, side-view sets in one muted
colour per scene plus a single red accent, framed split panels for inside-the-body shots, and dips through black instead
of hard cuts. exec() it after explainer_kit.py, scene_extras.py and med_extras.py.

  Figures ........ stickman(name, loc, h, face) -> person;  pose(person, t, POSE or dict, dur);  walk(person, t0, t1);  stand_at(person, t, loc)
  Look ........... flat_mat, story_floor (glossy floor that reflects the figures), backdrop, halo (soft glow disc), shade_disc
  Layout ......... panel(name, cx, cz, w, h, label): framed rectangle with a dark back and a small mono label
  Transitions .... dips([(t, d), ...]): one screen-fixed black sheet that dips to black around each scene change
  Text ........... set SEPTIC_FONT to a monospace bold font (JetBrains Mono) before the kit is loaded, for the typewriter look

Side view: figures stand in the XZ plane at y = 0 and face +X (face=+1) or -X (face=-1). Angles in poses are degrees,
positive = forward (toward the way the figure faces): arms swing forward / up, legs swing forward, torso leans forward,
knees bend back, elbows bend forward. Hip height is half the figure height.
"""
M_stick = new_mat('stick_near', (0.93, 0.93, 0.92), 0.6, emit=0.95)
M_stick_far = new_mat('stick_far', (0.66, 0.66, 0.68), 0.7, emit=0.45)
M_shadow = new_mat('stick_shadow', (0.0, 0.0, 0.0), 1.0, alpha=0.45)

POSES = {
    'stand':   dict(torso=0, neck=0, armN=6, elbN=8, armF=-6, elbF=8, legN=0, kneeN=0, legF=0, kneeF=0),
    'shock':   dict(torso=-6, neck=-8, armN=150, elbN=125, armF=150, elbF=125, legN=6, kneeN=4, legF=-6, kneeF=4),
    'hold':    dict(torso=0, neck=10, armN=55, elbN=55, armF=50, elbF=60, legN=0, kneeN=0, legF=0, kneeF=0),     # holding paper in front
    'sit':     dict(torso=5, neck=0, armN=30, elbN=40, armF=25, elbF=40, legN=90, kneeN=90, legF=86, kneeF=86),
    'sad_sit': dict(torso=24, neck=38, armN=38, elbN=35, armF=34, elbF=40, legN=88, kneeN=88, legF=84, kneeF=84),
    'lie':     dict(torso=0, neck=0, armN=8, elbN=6, armF=-8, elbF=6, legN=0, kneeN=0, legF=0, kneeF=0),
    'sit_up':  dict(torso=10, neck=0, armN=-20, elbN=10, armF=-25, elbF=10, legN=90, kneeN=0, legF=90, kneeF=0),  # sitting on a mat, legs out
    'crouch':  dict(torso=28, neck=8, armN=80, elbN=15, armF=70, elbF=25, legN=88, kneeN=92, legF=-12, kneeF=100),   # kneeling on the far knee
    'reach':   dict(torso=8, neck=5, armN=95, elbN=5, armF=80, elbF=15, legN=8, kneeN=6, legF=-8, kneeF=6),
    'hug':     dict(torso=10, neck=8, armN=80, elbN=70, armF=75, elbF=75, legN=0, kneeN=0, legF=0, kneeF=0),
    'play':    dict(torso=4, neck=-10, armN=120, elbN=20, armF=-30, elbF=20, legN=20, kneeN=30, legF=-15, kneeF=10),
}

def _seg(name, L, r, m, parent):
    """A limb: rounded rod from the joint (its parent's origin) straight down by L."""
    cyl(name, (0, 0, 0), r, L, m, seg=14, down=True, parent=parent, smooth=True)
    sphere(name + '_end', (0, 0, -L), r * 1.05, m, seg=12, parent=parent)

def stickman(name, loc, h=1.7, face=1, shadow=True):
    """White stick figure in side view. Returns a dict: root, joints (empties to rotate about Y), h, face."""
    root = empty('FIG_' + name, loc); root.rotation_euler = (0, 0, 0 if face > 0 else math.pi)
    rh, rt, rl = 0.115 * h, 0.05 * h, 0.04 * h
    hip = empty(f'FIG_{name}_hip', (0, 0, 0.5 * h), parent=root)
    torso = empty(f'FIG_{name}_torso', (0, 0, 0), parent=hip)
    Lt = 0.5 * h - 2 * rh - 0.03 * h
    cyl(f'FIG_{name}_spine', (0, 0, 0), rt, Lt, M_stick, seg=14, parent=torso, smooth=True)
    sphere(f'FIG_{name}_pelvis', (0, 0, 0), rt * 1.05, M_stick, seg=12, parent=torso)
    neck = empty(f'FIG_{name}_neck', (0, 0, Lt), parent=torso)
    sphere(f'FIG_{name}_head', (0, 0, rh + 0.02 * h), rh, M_stick, seg=20, parent=neck)
    J = dict(hip=hip, torso=torso, neck=neck)
    for side, dy, m in (('N', -0.03 * h, M_stick), ('F', 0.03 * h, M_stick_far)):
        sh = empty(f'FIG_{name}_arm{side}', (0, dy, Lt - 0.02 * h), parent=torso); _seg(f'FIG_{name}_uarm{side}', 0.19 * h, rl, m, sh)
        el = empty(f'FIG_{name}_elb{side}', (0, 0, -0.19 * h), parent=sh); _seg(f'FIG_{name}_farm{side}', 0.17 * h, rl * 0.95, m, el)
        lg = empty(f'FIG_{name}_leg{side}', (0, dy, 0), parent=hip); _seg(f'FIG_{name}_thigh{side}', 0.25 * h, rl * 1.1, m, lg)
        kn = empty(f'FIG_{name}_knee{side}', (0, 0, -0.25 * h), parent=lg); _seg(f'FIG_{name}_shin{side}', 0.24 * h, rl * 1.05, m, kn)
        J.update({'arm' + side: sh, 'elb' + side: el, 'leg' + side: lg, 'knee' + side: kn})
    if shadow:
        sd = sphere(f'FIG_{name}_shadow', (0, 0, 0.004), 0.22 * h, M_shadow, sx=1.0, sy=0.45, sz=0.01, seg=16, parent=root); sd.visible_shadow = False
    key(root, 'location', 0.0, tuple(root.location), ip='CONSTANT'); key(root, 'rotation_euler', 0.0, tuple(root.rotation_euler), ip='CONSTANT')
    p = dict(root=root, J=J, h=h, face=face); pose(p, 0.0, 'stand', dur=0); return p

_SIGN = dict(torso=1, neck=1, armN=-1, armF=-1, elbN=-1, elbF=-1, legN=-1, legF=-1, kneeN=1, kneeF=1)
def pose(p, t, which, dur=0.35):
    """Ease every joint into a pose between t - dur and t (dur=0: snap at t). which: a POSES name or a dict of angles."""
    ang = dict(POSES[which]) if isinstance(which, str) else dict(which)
    for k, deg in ang.items():
        o = p['J'][k]; v = (0.0, math.radians(deg) * _SIGN[k], 0.0)
        if dur > 0:
            key(o, 'rotation_euler', t - dur, tuple(o.rotation_euler), ip='SINE', ease='EASE_IN_OUT')
        o.rotation_euler = v; key(o, 'rotation_euler', t, v, ip='SINE', ease='EASE_IN_OUT')

def hold(p, t):
    """Key the current pose again at t (so the next pose starts its move from here, not from the last key)."""
    for o in p['J'].values(): key(o, 'rotation_euler', t, tuple(o.rotation_euler), ip='SINE', ease='EASE_IN_OUT')

def stand_at(p, t, loc, rot_y=0.0, ip='CONSTANT'):
    """Place (or teleport, while the camera is away) the figure's root; rot_y tilts the whole body (-90 = lying on its back)."""
    r = p['root']; key(r, 'location', t, loc, ip=ip); key(r, 'rotation_euler', t, (0, math.radians(rot_y), 0 if p['face'] > 0 else math.pi), ip=ip)

def walk(p, t0, t1, step=0.42, amp=24):
    """Leg and arm swing between t0 and t1 (combine with travel() on the root)."""
    t = t0; k = 0
    while t < t1:
        s = 1 if k % 2 else -1
        pose(p, t, dict(legN=amp * s, legF=-amp * s, kneeN=12 if s < 0 else 4, kneeF=12 if s > 0 else 4, armN=-amp * 0.7 * s, armF=amp * 0.7 * s), dur=0)
        t += step / 2; k += 1
    pose(p, t1, 'stand', dur=0.2)

# ---------------------------------------------------------------- look
def flat_mat(name, color, rough=0.85, emit=0.0, alpha=1.0):
    return new_mat(name, color, rough, emit=emit, spec=0.15, alpha=alpha)

def story_floor(name, x0, x1, color, gloss=0.28, y1=6.0, y0=-3.0):
    """Floor that softly reflects the figures (the wet-floor look). With a long lens, start it far in front (y0 = -16)."""
    m = new_mat(name + '_mat', color, gloss, spec=0.6)
    return box('ENV_' + name, x0, x1, y0, y1, -0.05, 0.0, m)

def backdrop(name, x0, x1, z1, color, y=1.6, emit=0.0):
    """Flat back wall in one colour."""
    return box('ENV_' + name, x0, x1, y, y + 0.05, 0.0, z1, flat_mat(name + '_mat', color, emit=emit))

def halo(name, loc, r, color, strength=1.2):
    """Soft glow disc (lamp, sun, window light) facing the camera: emission falling off to the rim."""
    m = new_mat(name + '_halo', color, 0.5, emit=strength); nt = m.node_tree; b = bsdf_of(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0 / r, 1.0 / r, 1.0 / r)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], b.inputs['Alpha']); b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = 1.0
    o = sphere('ENV_halo_' + name, loc, r, m, sy=0.02, seg=24); o.visible_shadow = False; return o

def shade_disc(name, loc, r):
    o = sphere('ENV_shade_' + name, loc, r, M_shadow, sy=0.45, sz=0.01, seg=16); o.visible_shadow = False; return o

def panel(name, cx, cz, w, h, label, y=0.4, back=(0.05, 0.06, 0.09), frame=(0.72, 0.74, 0.78), label_size=0.08):
    """Framed rectangle in the picture plane (split-screen look) with a dark back at depth y and a small label top-left.
    Put the panel's content between y = -0.2 and y - 0.05 inside its rectangle."""
    mf = flat_mat(name + '_frame', frame, emit=0.4); b = 0.018
    box(f'PNL_{name}_back', cx - w / 2, cx + w / 2, y, y + 0.02, cz - h / 2, cz + h / 2, flat_mat(name + '_back', back))
    for nm, x0, x1, z0, z1 in (('t', -w / 2, w / 2, h / 2 - b, h / 2), ('b', -w / 2, w / 2, -h / 2, -h / 2 + b), ('l', -w / 2, -w / 2 + b, -h / 2, h / 2), ('r', w / 2 - b, w / 2, -h / 2, h / 2)):
        box(f'PNL_{name}_{nm}', cx + x0, cx + x1, -0.30, -0.28, cz + z0, cz + z1, mf)
    lb = text(f'PNL_{name}_label', label, (0, 0, 0), label_size, flat_mat(name + '_lab', frame, emit=0.6))
    lb.data.align_x = 'LEFT'; lb.location = (cx - w / 2 + 0.06, -0.29, cz + h / 2 - 0.05 - label_size)
    return lb

def dips(times, d=0.22):
    """One black sheet fixed to the screen that dips to black around each time in `times` (scene changes without hard cuts)."""
    m = new_mat('dip_black', (0.0, 0.0, 0.0), 1.0, alpha=0.0)
    s = box('HUD_dip', -ASPECT * 2, ASPECT * 2, -2, 2, -0.001, 0.0, m, origin='center', parent=cam); s.location = (0, 0, -1.0)
    pts = [(0.0, (0, 0, 0), 0.0)]
    for t in sorted(times): pts += [(t - d, (0, 0, 0), 0.0), (t - 0.02, (0, 0, 0), 1.0), (t + 0.02, (0, 0, 0), 1.0), (t + d, (0, 0, 0), 0.0)]
    tint(m, pts); return s

def vignette(strength=0.55, depth=1.3):
    """Screen-fixed dark rim (the moody look): transparent in the middle, darker toward the corners. Behind the HUD labels."""
    m = new_mat('vignette', (0.0, 0.0, 0.0), 1.0); nt = m.node_tree; b = bsdf_of(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    sx, sy = 1.0 / (ASPECT * depth * 0.62), 1.0 / (depth * 0.62); mp.inputs['Scale'].default_value = (sx, sy, 1.0)
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.use_clamp = True; mul.inputs[1].default_value = strength * 1.6
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], inv.inputs[1]); nt.links.new(inv.outputs[0], mul.inputs[0]); nt.links.new(mul.outputs[0], b.inputs['Alpha'])
    s = box('HUD_vignette', -ASPECT * depth, ASPECT * depth, -depth, depth, -0.001, 0.0, m, origin='center', parent=cam); s.location = (0, 0, -depth)
    return s

# ================================================================ flat vector look (v0.3): no lamps, uniform ambient, outlines, long lens, letterbox
def flat_look(ambient=1.0, sky=(0.0, 0.0, 0.0), lens=80):
    """Shade everything flat like a vector illustration: hide every lamp, light the scene with a uniform white environment
    that only diffuse rays see (camera and reflections see `sky`), kill specular highlights (floors keep theirs), long lens."""
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.hide_render = True
    for m in bpy.data.materials:
        if not m.node_tree: continue
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b is None or m.name.endswith('_floor_mat'): continue
        for k in ('Specular IOR Level', 'Specular'):
            if k in b.inputs: b.inputs[k].default_value = 0.0; break
        b.inputs['Roughness'].default_value = 1.0
    nt = sc.world.node_tree; N = nt.nodes; L = nt.links
    out = next((n for n in N if n.type == 'OUTPUT_WORLD'), None) or N.new('ShaderNodeOutputWorld')
    lp = N.new('ShaderNodeLightPath'); amb = N.new('ShaderNodeBackground'); amb.inputs['Color'].default_value = (1, 1, 1, 1); amb.inputs['Strength'].default_value = ambient
    vis = N.new('ShaderNodeBackground'); vis.inputs['Color'].default_value = (*sky, 1); mx = N.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Diffuse Ray'], mx.inputs[0]); L.new(vis.outputs[0], mx.inputs[1]); L.new(amb.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    cam_d.lens = lens
    k = 36.0 / lens                                                          # screen-fixed objects were placed for a 36 mm lens:
    rig = empty('HUD_lensrig', (0, 0, 0), parent=cam); rig.scale = (k, k, 1.0)  # shrink them in x and y so they keep their screen size
    for o in [o for o in bpy.data.objects if o.parent == cam and o != rig]: o.parent = rig

M_outline = None
def outline(objs, width=0.012, color=(0.02, 0.02, 0.03)):
    """Dark contour around objects (inverted hull: a flipped, slightly thicker shell that only shows its back faces)."""
    global M_outline
    if M_outline is None:
        M_outline = bpy.data.materials.new('outline'); M_outline.use_nodes = True; nt = M_outline.node_tree
        for n in list(nt.nodes): nt.nodes.remove(n)
        o_ = nt.nodes.new('ShaderNodeOutputMaterial'); ge = nt.nodes.new('ShaderNodeNewGeometry'); tr = nt.nodes.new('ShaderNodeBsdfTransparent')
        em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (*color, 1); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(ge.outputs['Backfacing'], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0])   # hull faces turned to the camera: black; the rest: see-through
    for o in objs:
        if o.type not in ('MESH', 'CURVE', 'FONT') or o.data is None: continue
        if any(md.type == 'SOLIDIFY' and md.name == 'outline' for md in o.modifiers): continue
        try:
            n = len(o.data.materials); o.data.materials.append(M_outline)
            md = o.modifiers.new('outline', 'SOLIDIFY'); md.thickness = width; md.offset = 1.0; md.use_flip_normals = True; md.material_offset = n
        except Exception as ex: print('outline skipped', o.name, ex)

def outline_figure(p, width=0.012):
    outline([o for o in bpy.data.objects if o.name.startswith('FIG_' + p['root'].name[4:] + '_') and not o.name.endswith('_shadow')], width)

def letterbox(top=0.18):
    """Black band across the top of the screen (the captions sit in it)."""
    m = new_mat('letterbox', (0, 0, 0), 1.0); d = 1.0
    b = box('HUD_letterbox', -ASPECT * d, ASPECT * d, 0.5 * d - top * d, 0.6 * d, -0.001, 0.0, m, parent=cam, origin='center')
    b.location.z = -d + 0.002; return b                    # keep the box's own x/y centre

def lit_windows(name, x0, x1, z0, z1, y, rows, cols, color=(1.0, 0.82, 0.45), frac=0.35, seed=3, size=0.06):
    """Grid of small glowing windows (city at night, a building across the street)."""
    rnd = random.Random(seed); m = flat_mat(name + '_win', color, emit=1.6)
    for i in range(cols):
        for j in range(rows):
            if rnd.random() < frac:
                x = x0 + (x1 - x0) * (i + 0.5) / cols; z = z0 + (z1 - z0) * (j + 0.5) / rows
                box(f'ENV_{name}_w{i}_{j}', x - size / 2, x + size / 2, y - 0.01, y, z - size * 0.7, z + size * 0.7, m)

def skyline(name, x0, x1, y, color, seed=7, hmin=0.8, hmax=2.4, zbase=0.0, windows=True):
    """Row of flat building silhouettes with a few lit windows."""
    rnd = random.Random(seed); m = flat_mat(name + '_bld', color); x = x0
    while x < x1:
        w = rnd.uniform(0.35, 0.8); h = rnd.uniform(hmin, hmax)
        box(f'ENV_{name}_b{x:.2f}', x, x + w, y, y + 0.05, zbase, zbase + h, m)
        if windows: lit_windows(f'{name}{x:.2f}', x + 0.05, x + w - 0.05, zbase + 0.15, zbase + h - 0.1, y - 0.001, int(h / 0.22), max(1, int(w / 0.16)), frac=0.3, seed=int(x * 100))
        x += w + rnd.uniform(0.0, 0.12)

def door(name, x, y, w=0.85, h=2.05, color=(0.24, 0.16, 0.10), frame=(0.10, 0.07, 0.05), label=None):
    """Flat door with frame, two panels and a knob (wall props)."""
    box(f'ENV_{name}_frame', x - w / 2 - 0.06, x + w / 2 + 0.06, y - 0.01, y, 0.0, h + 0.06, flat_mat(name + '_fr', frame))
    box(f'ENV_{name}_leaf', x - w / 2, x + w / 2, y - 0.02, y - 0.01, 0.0, h, flat_mat(name + '_lf', color))
    pm = flat_mat(name + '_pn', tuple(c * 0.8 for c in color))
    for z0, z1 in ((0.15, 0.95), (1.1, 1.9)): box(f'ENV_{name}_p{z0}', x - w / 2 + 0.1, x + w / 2 - 0.1, y - 0.025, y - 0.02, z0, z1, pm)
    sphere(f'ENV_{name}_knob', (x + w / 2 - 0.1, y - 0.04, 1.0), 0.03, flat_mat(name + '_kn', (0.85, 0.75, 0.45), emit=0.5), seg=10)
    if label: text(f'ENV_{name}_lab', label, (x, y - 0.03, h + 0.22), 0.09, flat_mat(name + '_lb', (0.85, 0.86, 0.9), emit=0.6))

def bob(p, t0, t1, amp=0.008, period=1.6):
    """Breathing: the hip rises and falls a little (separate channel from the pose rotations)."""
    hp = p['J']['hip']; z0 = hp.location.z; t = t0; k = 0
    while t <= t1:
        key(hp, 'location', t, (0, 0, z0 + (amp if k % 2 else 0.0)), ip='SINE', ease='EASE_IN_OUT'); t += period / 2; k += 1
