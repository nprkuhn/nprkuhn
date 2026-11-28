# Generates the three PLU VALUE logo concepts (symbols + horizontal lockups) as pure-path SVGs.
H = 100.0   # cap height of the constructed wordmark
W = 21.0    # stem weight

def f(v): return ("%.2f" % v).rstrip("0").rstrip(".")

def glyph(ch, x):
    """Return (path_d, advance) for a geometric letter, origin top-left at x."""
    w = W
    if ch == "L":
        d = f"M{f(x)},0H{f(x+w)}V{f(H-w)}H{f(x+58)}V{f(H)}H{f(x)}Z"; return d, 58
    if ch == "E":
        m = (H - w) / 2
        d = (f"M{f(x)},0H{f(x+58)}V{f(w)}H{f(x+w)}V{f(m)}H{f(x+53)}V{f(m+w)}H{f(x+w)}"
             f"V{f(H-w)}H{f(x+58)}V{f(H)}H{f(x)}Z"); return d, 58
    if ch == "P":
        r = 30; b = 34
        d = (f"M{f(x)},0H{f(x+b)}A{r},{r} 0 0 1 {f(x+b)},{2*r}H{f(x+w)}V{f(H)}H{f(x)}Z"
             f"M{f(x+w)},{f(w)}V{f(2*r-w)}H{f(x+b)}A{f(r-w)},{f(r-w)} 0 0 0 {f(x+b)},{f(w)}Z"); return d, b + r
    if ch == "U":
        R = 33; y = H - R
        d = (f"M{f(x)},0H{f(x+w)}V{f(y)}A{f(R-w)},{f(R-w)} 0 0 0 {f(x+2*R-w)},{f(y)}V0H{f(x+2*R)}"
             f"V{f(y)}A{R},{R} 0 0 1 {f(x)},{f(y)}Z"); return d, 2 * R
    k = 0.26
    if ch == "V":
        t = 30 / (2 * k)
        d = (f"M{f(x)},0H{f(x+22)}L{f(x+37)},{f(t)}L{f(x+52)},0H{f(x+74)}L{f(x+48)},{f(H)}H{f(x+26)}Z"); return d, 74
    if ch == "A":
        t = 30 / (2 * k); ya = H - t
        y1, y2 = 64, 82
        d = (f"M{f(x)},{f(H)}L{f(x+26)},0H{f(x+48)}L{f(x+74)},{f(H)}H{f(x+52)}L{f(x+52-k*(H-y2))},{f(y2)}"
             f"H{f(x+22+k*(H-y2))}L{f(x+22)},{f(H)}Z"
             f"M{f(x+22+k*(H-y1))},{f(y1)}H{f(x+52-k*(H-y1))}L{f(x+37)},{f(ya)}Z"); return d, 74
    raise ValueError(ch)

def word(text, x0=0.0, track=13.0, space=30.0):
    ds, x = [], x0
    pairs = {("L", "U"): -2, ("V", "A"): -16, ("A", "L"): -4, ("P", "L"): 0}
    prev = None
    for ch in text:
        if ch == " ":
            x += space; prev = None; continue
        if prev: x += pairs.get((prev, ch), 0)
        d, adv = glyph(ch, x); ds.append(d); x += adv + track; prev = ch
    return " ".join(ds), x - track

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')

# ---------- Concept A — "Plus parcellaire": one plot, cut by an off-centre plus ----------
def concept_a(fill="#000"):
    # Centred plus cut through one plot -> 4 lots; the top-right lot is left open (outline) = the freed potential.
    o, s, g, r, sw = 32, 192, 26, 12, 15
    a = (s - g) / 2
    lots = [(o, o), (o + a + g, o), (o, o + a + g), (o + a + g, o + a + g)]
    out = ""
    for i, (x, y) in enumerate(lots):
        rect = f"M{f(x+r)},{f(y)}H{f(x+a-r)}A{r},{r} 0 0 1 {f(x+a)},{f(y+r)}V{f(y+a-r)}A{r},{r} 0 0 1 {f(x+a-r)},{f(y+a)}H{f(x+r)}A{r},{r} 0 0 1 {f(x)},{f(y+a-r)}V{f(y+r)}A{r},{r} 0 0 1 {f(x+r)},{f(y)}Z"
        if i == 1:
            ri = r - sw / 2 if r > sw / 2 else 3
            xi, yi, ai = x + sw, y + sw, a - 2 * sw
            rect += f"M{f(xi+ri)},{f(yi)}H{f(xi+ai-ri)}A{f(ri)},{f(ri)} 0 0 1 {f(xi+ai)},{f(yi+ri)}V{f(yi+ai-ri)}A{f(ri)},{f(ri)} 0 0 1 {f(xi+ai-ri)},{f(yi+ai)}H{f(xi+ri)}A{f(ri)},{f(ri)} 0 0 1 {f(xi)},{f(yi+ai-ri)}V{f(yi+ri)}A{f(ri)},{f(ri)} 0 0 1 {f(xi+ri)},{f(yi)}Z"
        out += f'<path fill-rule="evenodd" fill="{fill}" d="{rect}"/>'
    return out

# ---------- Concept B — "P en lots": a stencil P, stem and bowl as two separate lots ----------
def concept_b(fill="#000"):
    # stem 52 wide, bowl = D shape; vertical gap 16 separates them; square-ish counter
    x0, y0, y1 = 52, 28, 228
    st = 54; gap = 16; R = 66                    # bowl outer radius
    bx = x0 + st + gap                           # bowl starts after the cut
    by0, by1 = y0, y0 + 2 * R                    # bowl spans 28..160
    bstraight = 22                               # straight run before the arc
    ax = bx + bstraight
    ri = R - 50                                  # inner radius (bowl weight 50)
    stem = f'<path d="M{x0},{y0}H{x0+st}V{y1}H{x0}Z" fill="{fill}"/>'
    bowl = (f'<path fill-rule="evenodd" fill="{fill}" d="M{bx},{by0}H{ax}A{R},{R} 0 0 1 {ax},{by1}H{bx}Z'
            f'M{bx},{by0+50}V{by1-50}H{ax}A{ri},{ri} 0 0 0 {ax},{by0+50}Z"/>')
    return stem + bowl

# ---------- Concept C — "Divisions": a plot halved again and again, smallest lot = the accessible one ----------
def concept_c(fill="#000", accent=None):
    o, s, g, r = 32, 192, 14, 8
    h = (s - g) / 2                               # 89
    big = (o, o, h, s)                            # 1/2
    tr = (o + h + g, o, h, h)                     # 1/4
    q = (h - g) / 2                               # 37.5
    br1 = (o + h + g, o + h + g, q, h)            # 1/8
    br2 = (o + h + g + q + g, o + h + g, q, q)    # 1/16
    br3 = (o + h + g + q + g, o + h + g + q + g, q, q)  # 1/16 (the "first key" lot)
    out = ""
    for i, (x, y, w, hh) in enumerate([big, tr, br1, br2, br3]):
        c = accent if (accent and i == 4) else fill
        out += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(hh)}" rx="{r}" fill="{c}"/>'
    return out

def lockup(symbol_body, name, fill="#000"):
    d, ww = word("PLU VALUE")
    scale = 0.78; tx = 256 + 8; ty = (256 - H * scale) / 2
    width = tx + ww * scale + 32
    body = (f'{symbol_body}<path transform="translate({f(tx)} {f(ty)}) scale({scale})" '
            f'fill="{fill}" fill-rule="evenodd" d="{d}"/>')
    return svg(width, 256, body, name)

concepts = {"a": ("PLU VALUE — Plus parcellaire", concept_a()),
            "b": ("PLU VALUE — P en lots", concept_b()),
            "c": ("PLU VALUE — Divisions", concept_c())}
for k, (t, body) in concepts.items():
    open(f"concept-{k}-symbol.svg", "w").write(svg(256, 256, body, t))
    open(f"concept-{k}-lockup.svg", "w").write(lockup(body, t))
d, ww = word("PLU VALUE")
open("wordmark.svg", "w").write(svg(ww + 20, H + 20, f'<path transform="translate(10 10)" fill-rule="evenodd" d="{d}"/>', "PLU VALUE wordmark"))
print("ok", ww)
