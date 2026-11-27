import math, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT = sys.argv[1]

def text_path(txt, font, size, x, y, track=0):
    f = TTFont(font); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    upm = f['head'].unitsPerEm; s = size/upm
    pen = SVGPathPen(gs); cx = x
    for ch in txt:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s,0,0,-s,cx,y))
        gs[g].draw(tp)
        cx += gs[g].width*s + track
    return pen.getCommands(), cx - track - x

def svg(vb_w, body, title, vb_h=256):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb_w} {vb_h}" width="{vb_w}" height="{vb_h}" role="img"><title>{title}</title>{body}</svg>\n'

def pts(p): return " ".join(f"{a:.2f},{b:.2f}" for a,b in p)

# ---------- A : Sous un même toit (E under a gable roof) ----------
t30 = math.tan(math.radians(30))
def concept_a(ox=0, oy=0, s=1.0):
    L,R,B,E = 44,212,207,95
    P = E - (R-L)/2*t30          # 30 deg roof
    spine = 80                   # spine right edge
    g1=(119,141); g2=(163,185)   # two slots, open on the right
    mid_end = 196                # middle arm slightly shorter
    d=[(L,B),(L,E),(128,P),(R,E),(R,g1[0]),(spine,g1[0]),(spine,g1[1]),(mid_end,g1[1]),(mid_end,g2[0]),(spine,g2[0]),(spine,g2[1]),(R,g2[1]),(R,B)]
    outer = "M" + " L".join(f"{ox+s*x:.2f} {oy+s*y:.2f}" for x,y in d) + " Z"
    return f'<path fill="#000" d="{outer}"/>'

# ---------- B : Soleil levant (sun + house-shaped rays) ----------
def concept_b(ox=0, oy=0, s=1.0):
    cx, cy = 128, 162
    parts = []
    # half disc sun
    r = 52
    parts.append(f'M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} Z')
    # rays: little houses pointing outward
    for ang in (150,120,90,60,30):
        a = math.radians(ang)
        ux, uy = math.cos(a), -math.sin(a)      # outward
        vx, vy = -uy, ux                        # lateral
        r0, r1, hw = 66, 84, 15
        r2 = r1 + hw  # 45deg roof
        loc = [(r0,-hw),(r1,-hw),(r2,0),(r1,hw),(r0,hw)]
        P = [(cx+ux*rr+vx*ll, cy+uy*rr+vy*ll) for rr,ll in loc]
        parts.append("M" + " L".join(f"{x:.2f} {y:.2f}" for x,y in P) + " Z")
    # horizon line
    parts.append(f'M28 {cy+14} H228 V{cy+30} H28 Z')
    d = " ".join(parts)
    return f'<g transform="translate({ox} {oy}) scale({s})"><path fill="#000" d="{d}"/></g>'

# ---------- C : La place libre (round table, one free seat) ----------
def concept_c(ox=0, oy=0, s=1.0):
    cx, cy = 128, 128
    out = [f'<circle cx="{cx}" cy="{cy}" r="52"/>']
    R, rs = 92, 19
    for i in range(8):
        a = math.radians(-90 + i*45)
        x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        if i == 4:  # bottom seat: free -> ring
            out.append(f'<path fill-rule="evenodd" d="M{x-rs:.2f} {y:.2f} A{rs} {rs} 0 1 0 {x+rs:.2f} {y:.2f} A{rs} {rs} 0 1 0 {x-rs:.2f} {y:.2f} Z M{x-rs+7:.2f} {y:.2f} A{rs-7} {rs-7} 0 1 1 {x+rs-7:.2f} {y:.2f} A{rs-7} {rs-7} 0 1 1 {x-rs+7:.2f} {y:.2f} Z"/>')
        else:
            out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rs}"/>')
    return f'<g transform="translate({ox} {oy}) scale({s})" fill="#000">{"".join(out)}</g>'

INTER_B = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
INTER_M = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
CALADEA = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"

def lockup(name, sym, font, lines, size, track, title, sub=None, sz=176, gap=36):
    s = sz/256; body = sym(24, (256-sz)/2, s)
    tx = 24 + sz + gap
    lh = size*1.08
    n = len(lines) + (1 if sub else 0)
    total = size*0.73 + lh*(len(lines)-1) + (size*0.55 if sub else 0)
    y = 128 - total/2 + size*0.73
    w = 0
    for ln in lines:
        d, lw = text_path(ln, font, size, tx, y, track); body += f'<path fill="#000" d="{d}"/>'; w = max(w, lw); y += lh
    if sub:
        d, lw = text_path(sub, INTER_M, size*0.36, tx, y - lh + size*0.62, size*0.36*0.18); body += f'<path fill="#555" d="{d}"/>'; w=max(w,lw)
    W = int(tx + w + 24)
    open(f"{OUT}/{name}", "w").write(svg(W, body, title))

for n, fn in (("a", concept_a), ("b", concept_b), ("c", concept_c)):
    open(f"{OUT}/concept-{n}-symbol.svg","w").write(svg(256, fn(), f"Experts' Village concept {n.upper()}"))

lockup("concept-a-lockup.svg", concept_a, INTER_B, ["EXPERTS’", "VILLAGE"], 78, 3, "Experts' Village A")
lockup("concept-b-lockup.svg", concept_b, CALADEA, ["Experts’", "Village"], 82, 0, "Experts' Village B", sz=236, gap=8)
lockup("concept-c-lockup.svg", concept_c, INTER_SB, ["Experts’ Village"], 66, -0.5, "Experts' Village C")
print("ok")
