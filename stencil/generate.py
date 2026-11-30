#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Erzeugt die Sprühschablonen (STL) für Bild- und Wortmarke aus den Logo-SVGs.

Aufruf:  python3 generate.py      (benötigt: pip install numpy shapely manifold3d)

Druckorientierung: Die Seite auf dem Druckbett ist die SPRÜHSEITE. Das Modell
ist deshalb gespiegelt. Die Stege liegen in den untersten Schichten (ohne
Support druckbar); nach dem Umdrehen bleibt unter ihnen ein Spalt frei.
"""
import re, struct, xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
from manifold3d import CrossSection, FillRule, Manifold
from shapely.geometry import Polygon, LineString, LinearRing, Point, box
from shapely.ops import unary_union
from shapely import affinity

# Maße in mm
PLATE_MAX     = 176.0   # A1 mini: 180 x 180, je 2 mm Reserve
ICON_WIDTH    = 120.0
ICON_MARGIN   = 20.0    # Rand Motiv -> Plattenkante
WORD_MARGIN   = 10.0
WORD_WIDTH    = 165.0
WORD_ANGLE    = 45.0    # Grad; nur schräg passt die Wortmarke in dieser Breite aufs Bett
THICKNESS     = 1.6     # Plattendicke
BRIDGE_H      = 0.6     # Steghöhe (3 Schichten à 0,2) -> 1,0 mm Spalt darunter
BRIDGE_W_ICON = 1.2
BRIDGE_W_WORD = 0.9
OVERLAP       = 0.8     # Überlappung der Stege in die Platte
ENGRAVE       = 0.4     # Tiefe der Markierungen auf der Sprühseite
CORNER_R      = 4.0

NS='{http://www.w3.org/2000/svg}'
ROOT=Path(__file__).resolve().parent.parent/'logo'
def icon():
    parts=[]
    for e in ET.parse(ROOT/'heimeliq-icon.svg').iter():
        if e.tag==NS+'line':
            g=LineString([(float(e.get('x1')),float(e.get('y1'))),(float(e.get('x2')),float(e.get('y2')))]).buffer(2.25,quad_segs=32)
        elif e.tag==NS+'rect' and e.get('class')=='heimeliq-stroke':
            x,y,w,h=(float(e.get(k)) for k in ('x','y','width','height'))
            g=LineString([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y),(x+w,y)]).buffer(2.25,quad_segs=32)
            m=re.match(r'rotate\((.*)\)',e.get('transform') or '')
            if m: g=affinity.rotate(g,float(m[1]),origin=(0,0))
        else: continue
        parts.append(g)
    return unary_union(parts)
def wordmark():
    d=next(e.get('d') for e in ET.parse(ROOT/'heimeliq-logo.svg').iter(NS+'path') if e.get('id')=='text3')
    tok=re.findall(r'[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?',d)
    i=0;cmd=None;cur=np.zeros(2);sub=[];rings=[]
    def num():
        nonlocal i; i+=1; return float(tok[i-1])
    def pt(): return np.array([num(),num()])
    while i<len(tok):
        if tok[i].isalpha():
            cmd=tok[i];i+=1
            if cmd in 'zZ':
                rings.append(sub);cur=sub[0].copy();sub=[];continue
        rel=cur if cmd.islower() else 0
        c=cmd.lower()
        if c=='m':
            cur=rel+pt();sub=[cur];cmd='l' if cmd=='m' else 'L'
        else:
            if not sub: sub=[cur]
            if c=='l': cur=rel+pt();sub.append(cur)
            elif c=='h': v=num();cur=np.array([cur[0]+v if cmd=='h' else v,cur[1]]);sub.append(cur)
            elif c=='v': v=num();cur=np.array([cur[0],cur[1]+v if cmd=='v' else v]);sub.append(cur)
            elif c=='q':
                p1=rel+pt();p2=rel+pt()
                for t in np.linspace(0,1,17)[1:]:
                    sub.append((1-t)**2*cur+2*t*(1-t)*p1+t*t*p2)
                cur=p2
            else: raise ValueError(cmd)
    # nonzero fill: glyphs contain overlapping contours (stems + serifs)
    def ccw(r): return LinearRing(r).is_ccw
    outer=ccw(max(rings,key=lambda r:Polygon(r).area))
    solid=unary_union([Polygon(r).buffer(0) for r in rings if ccw(r)==outer])
    holes=unary_union([Polygon(r).buffer(0) for r in rings if ccw(r)!=outer])
    return solid.difference(holes)
def fit(g,width):
    x0,y0,x1,y1=g.bounds; s=width/(x1-x0)
    g=affinity.translate(g,-(x0+x1)/2,-(y0+y1)/2)
    g=affinity.scale(g,s,-s,origin=(0,0))   # SVG y down -> mm y up
    return g
def polys(g): return [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']

def bridge(cut, start, direction, width):
    """Steg vom Punkt `start` (in einer Insel) in `direction` über den ersten Ausschnitt."""
    p = np.array(start, float); d = np.array(direction, float); d /= np.linalg.norm(d)
    assert not cut.contains(Point(p)), f'Startpunkt {start} liegt im Ausschnitt'
    hit = LineString([p, p + 200 * d]).intersection(cut)
    segs = [hit] if hit.geom_type == 'LineString' else list(hit.geoms)
    spans = [sorted(np.dot(np.array(c) - p, d) for c in s.coords) for s in segs if s.length > 1e-6]
    a, b = min((s[0], s[-1]) for s in spans)
    return LineString([p + (a - OVERLAP) * d, p + (b + OVERLAP) * d]).buffer(width / 2, cap_style='flat')

def icon_bridges(cut):
    up, down, left, right = (0, 1), (0, -1), (-1, 0), (1, 0)
    t = np.radians(8.1210593); axis = np.array([-np.sin(t), np.cos(t)])   # lehnendes Buch
    k = (cut.bounds[2] - cut.bounds[0]) / 136.0     # Positionen gelten für 136 mm Motivbreite
    lean = np.array(max((p for p in polys(box(-90, -90, 90, 90).difference(cut))
                         if 27 < p.bounds[0] / k < 29), key=lambda p: p.area).centroid.coords[0]) / k
    spec = [
        # Regalinneres -> Außenfläche
        ((-30, 48), up), ((30, 48), up), ((-52, -20), left), ((52, -20), right),
        # drei stehende Bücher: oben und unten
        ((-33, 0), up), ((-33, 0), down),
        ((-11.6, 0), up), ((-11.6, 0), down),
        ((8.9, -20), up), ((8.9, -20), down),
        # lehnendes Buch: entlang seiner Achse
        (lean, axis), (lean, -axis),
        # Dreieck: unten und zum Buch links daneben
        ((26.5, -40), down), ((25.0, -20), left),
    ]
    return [bridge(cut, np.array(s) * k, d, BRIDGE_W_ICON) for s, d in spec]

def word_bridges(cut):
    spec = []
    for p in polys(box(-90, -40, 90, 40).difference(cut)):
        if p.bounds[0] > -80:                       # Inseln: e, e, q
            x0, _, x1, _ = p.bounds
            x = (x0 + x1) / 2
            seg = p.intersection(LineString([(x, -40), (x, 40)]))
            c = (x, seg.centroid.y)
            spec += [(c, (0, 1)), (c, (0, -1))]
    assert len(spec) == 6
    return [bridge(cut, s, d, BRIDGE_W_WORD) for s, d in spec]

def marks(plate):
    """Pfeil = oben, Striche = Mitte der übrigen Kanten (Ausrichthilfe)."""
    x0, y0, x1, y1 = plate.bounds
    return unary_union([
        Polygon([(-4, y1 - 7), (4, y1 - 7), (0, y1 - 2)]),
        box(-0.5, y0, 0.5, y0 + 7),
        box(x0, -0.5, x0 + 7, 0.5),
        box(x1 - 7, -0.5, x1, 0.5),
    ])

def section(g):
    rings = []
    for p in polys(g):
        rings += [np.array(r.coords)[:-1] for r in [p.exterior, *p.interiors]]
    return CrossSection(rings, FillRule.EvenOdd)

def write_stl(path, solid):
    mesh = solid.to_mesh()
    v = np.array(mesh.vert_properties)[:, :3]; f = np.array(mesh.tri_verts)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(f), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    rec['n'] = n; rec['v'] = tri
    path.write_bytes(b'heimeliq stencil (mm)'.ljust(80, b' ') + struct.pack('<I', len(f)) + rec.tobytes())

def build(motif, make_bridges, width, margin):
    cut = fit(motif, width)
    x0, y0, x1, y1 = cut.bounds
    plate = box(x0 - margin, y0 - margin, x1 + margin, y1 + margin)
    plate = plate.buffer(-CORNER_R).buffer(CORNER_R, quad_segs=16)
    material = plate.difference(cut)
    bridges = unary_union(make_bridges(cut))
    return cut, plate, material, bridges

def solid_for(plate, material, bridges):
    mirror = lambda g: affinity.scale(g, -1, 1, origin=(0, 0))   # Sprühseite liegt auf dem Bett
    full = section(mirror(material)).extrude(THICKNESS)
    full -= section(mirror(marks(plate))).extrude(ENGRAVE + 0.1).translate((0, 0, -0.1))
    return full + section(mirror(bridges)).extrude(BRIDGE_H)

if __name__ == '__main__':
    out = Path(__file__).resolve().parent
    for name, motif, mk, width, margin, angle in [
            ('icon', icon(), icon_bridges, ICON_WIDTH, ICON_MARGIN, 0.0),
            ('wortmarke', wordmark(), word_bridges, WORD_WIDTH, WORD_MARGIN, WORD_ANGLE)]:
        cut, plate, material, bridges = build(motif, mk, width, margin)
        solid = solid_for(plate, material, bridges).rotate((0, 0, angle))
        parts = len(solid.decompose())
        assert parts == 1, f'{name}: {parts} lose Teile'
        b = solid.bounding_box()
        assert max(b[3] - b[0], b[4] - b[1]) <= PLATE_MAX + 1e-6, f'{name}: Platte zu groß'
        file = out / f'heimeliq-schablone-{name}.stl'
        write_stl(file, solid)
        print(f'{file.name}: {b[3]-b[0]:.1f} x {b[4]-b[1]:.1f} x {b[5]-b[2]:.1f} mm, '
              f'Motiv {cut.bounds[2]-cut.bounds[0]:.1f} x {cut.bounds[3]-cut.bounds[1]:.1f} mm, '
              f'{len(polys(material))-1} Inseln, 1 zusammenhängendes Teil')
