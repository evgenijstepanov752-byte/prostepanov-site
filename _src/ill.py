#!/usr/bin/env python3
"""Векторные промышленные иллюстрации сайта → media/ill/*.svg  (python3 _src/ill.py)"""
import os, random, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "media/ill"); os.makedirs(OUT, exist_ok=True)
SIL = "#07121F"; SIL2 = "#0C1B2E"; LIT = "#FFB25C"; LIT2 = "#FFD79A"

def svg(w, h, body, defs=""):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' preserveAspectRatio='xMidYMax slice'><defs>{defs}</defs>{body}</svg>"

GLOW = "<filter id='gl' x='-200%' y='-200%' width='500%' height='500%'><feGaussianBlur stdDeviation='2.2'/></filter><filter id='gl2' x='-50%' y='-50%' width='200%' height='200%'><feGaussianBlur stdDeviation='18'/></filter>"
def sky(id_, top="#0B1A2D", mid="#1E3350", low="#7A4A35", hor="#E8853A"):
    return f"<linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='.55' stop-color='{mid}'/><stop offset='.82' stop-color='{low}'/><stop offset='1' stop-color='{hor}'/></linearGradient>"

def lights(pts, r=1.8):
    a = "".join(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r*2.6:.1f}' fill='{LIT}' opacity='.55'/>" for x, y in pts)
    b = "".join(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{LIT2}'/>" for x, y in pts)
    return f"<g filter='url(#gl)'>{a}</g><g>{b}</g>"

# ---------- refinery skyline ----------
def column(x, w, h, g, L):
    s = f"<rect x='{x}' y='{g-h}' width='{w}' height='{h}' fill='{SIL}'/><rect x='{x+w*.2}' y='{g-h-14}' width='{w*.6}' height='16' fill='{SIL}'/><rect x='{x+w*.45}' y='{g-h-40}' width='{w*.1}' height='28' fill='{SIL}'/>"
    y = g - h + 30
    while y < g - 20:
        s += f"<rect x='{x-7}' y='{y}' width='{w+14}' height='4' fill='{SIL}'/><line x1='{x-7}' y1='{y}' x2='{x-7}' y2='{y-16}' stroke='{SIL}' stroke-width='1.5'/><line x1='{x+w+7}' y1='{y}' x2='{x+w+7}' y2='{y-16}' stroke='{SIL}' stroke-width='1.5'/>"
        L += [(x - 4, y - 3), (x + w + 4, y - 3)] if random.random() < .8 else []
        y += random.choice([34, 42, 50])
    s += f"<line x1='{x+w+3}' y1='{g-h+10}' x2='{x+w+3}' y2='{g}' stroke='{SIL}' stroke-width='2'/>"
    for k in range(int(h/14)):
        s += f"<line x1='{x+w}' y1='{g-h+10+k*14}' x2='{x+w+6}' y2='{g-h+10+k*14}' stroke='{SIL}' stroke-width='1.2'/>"
    L.append((x + w / 2, g - h - 40))
    return s
def tank(x, w, h, g, L):
    L += [(x + w * .2, g - h + 6), (x + w * .8, g - h + 6)]
    return f"<rect x='{x}' y='{g-h}' width='{w}' height='{h}' fill='{SIL}'/><ellipse cx='{x+w/2}' cy='{g-h}' rx='{w/2}' ry='{w*.12}' fill='{SIL}'/><path d='M{x} {g-h*.55} H{x+w}' stroke='{SIL2}' stroke-width='2'/>"
def stack(x, w, h, g, L):
    L.append((x + w / 2, g - h - 4))
    return f"<path d='M{x} {g} L{x+w*.15} {g-h} H{x+w*.85} L{x+w} {g}Z' fill='{SIL}'/><rect x='{x+w*.05}' y='{g-h*.7}' width='{w*.9}' height='5' fill='{SIL2}'/>"
def flare(x, h, g):
    return (f"<rect x='{x-2.5}' y='{g-h}' width='5' height='{h}' fill='{SIL}'/>" +
            "".join(f"<line x1='{x}' y1='{g-h+k*30}' x2='{x+(18 if k%2 else -18)}' y2='{g-h+k*30+30}' stroke='{SIL}' stroke-width='1.4'/>" for k in range(int(h/30))) +
            f"<g filter='url(#gl2)'><ellipse cx='{x}' cy='{g-h-14}' rx='26' ry='38' fill='#FF8A2A' opacity='.7'/></g><path d='M{x} {g-h-38} C{x+10} {g-h-22} {x+8} {g-h-6} {x} {g-h-2} C{x-8} {g-h-6} {x-10} {g-h-20} {x} {g-h-38}Z' fill='#FFC46B'/><path d='M{x} {g-h-26} C{x+5} {g-h-16} {x+4} {g-h-6} {x} {g-h-3} C{x-4} {g-h-6} {x-5} {g-h-14} {x} {g-h-26}Z' fill='#FFF1C9'/>")
def rack(x1, x2, y, g, L):
    s = f"<rect x='{x1}' y='{y}' width='{x2-x1}' height='5' fill='{SIL}'/><rect x='{x1}' y='{y+16}' width='{x2-x1}' height='3' fill='{SIL}'/>"
    for x in range(int(x1), int(x2), 46):
        s += f"<rect x='{x}' y='{y}' width='4' height='{g-y}' fill='{SIL}'/><line x1='{x}' y1='{y+19}' x2='{x+46}' y2='{y+40}' stroke='{SIL}' stroke-width='1.2'/>"
        if random.random() < .35: L.append((x + 23, y + 10))
    return s

def refinery(W, H, g, seed=3, scale=1.0, x0=0):
    random.seed(seed); L = []; s = ""
    x = x0
    while x < W:
        t = random.random()
        if t < .32:
            w = random.randint(26, 40) * scale; h = random.randint(220, 380) * scale; s += column(x, w, h, g, L); x += w + random.randint(20, 46)
        elif t < .52:
            w = random.randint(70, 120) * scale; h = random.randint(50, 90) * scale; s += tank(x, w, h, g, L); x += w + random.randint(14, 30)
        elif t < .66:
            w = random.randint(22, 34) * scale; h = random.randint(260, 420) * scale; s += stack(x, w, h, g, L); x += w + random.randint(26, 50)
        elif t < .74:
            s += flare(x + 20, random.randint(300, 430) * scale, g); x += 60
        else:
            w = random.randint(120, 220); s += rack(x, x + w, g - random.randint(90, 140) * scale, g, L); x += w
    return s, L

def hero():
    W, H, g = 1600, 760, 700
    d = GLOW + "<linearGradient id='hz' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#142B46' stop-opacity='0'/><stop offset='.62' stop-color='#3B3445' stop-opacity='.35'/><stop offset='.9' stop-color='#C2672A' stop-opacity='.55'/><stop offset='1' stop-color='#F08A3A' stop-opacity='.7'/></linearGradient>" \
        "<linearGradient id='gr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0A1522'/><stop offset='1' stop-color='#050B14'/></linearGradient>"
    back, Lb = refinery(W, H, g - 8, seed=11, scale=.72, x0=-40)
    back = back.replace(SIL, "#12233A").replace(SIL2, "#183050")
    front, Lf = refinery(W, H, g, seed=5, scale=1.0, x0=380)
    grid = "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='{H}' stroke='#fff' stroke-opacity='.035'/>" for x in range(0, W, 48)) + "".join(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#fff' stroke-opacity='.035'/>" for y in range(0, H, 48))
    dims = f"<g stroke='#F07818' stroke-opacity='.55' stroke-width='1.2' fill='none'><path d='M1460 300 V{g}'/><path d='M1450 300 h20 M1450 {g} h20'/></g><text x='1478' y='{(300+g)/2}' fill='#F6A35C' fill-opacity='.8' font-family='monospace' font-size='13' transform='rotate(90 1478 {(300+g)/2})'>H = 42 000</text>"
    body = f"<rect width='{W}' height='{H}' fill='url(#hz)'/>{grid}{back}{lights(Lb,1.3)}{front}{lights(Lf)}{dims}<rect y='{g}' width='{W}' height='{H-g}' fill='url(#gr)'/>" + \
           "".join(f"<rect x='{x-1}' y='{g+4}' width='2' height='{random.randint(10,40)}' fill='{LIT}' opacity='.18'/>" for x, y in Lf[::2])
    open(os.path.join(OUT, "hero-plant.svg"), "w").write(svg(W, H, body, d))

# ---------- sunset scene cards ----------
def scene(name, draw, seed=1):
    random.seed(seed)
    W, H, g = 800, 500, 420
    d = GLOW + sky("sk") + "<linearGradient id='wt' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3A2A2A'/><stop offset='1' stop-color='#081320'/></linearGradient><radialGradient id='sun' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFC26B' stop-opacity='.95'/><stop offset='.35' stop-color='#F08A3A' stop-opacity='.55'/><stop offset='1' stop-color='#F08A3A' stop-opacity='0'/></radialGradient>"
    sx = random.randint(420, 620)
    base = f"<rect width='{W}' height='{H}' fill='url(#sk)'/><circle cx='{sx}' cy='{g-6}' r='190' fill='url(#sun)'/>" + \
           "".join(f"<circle cx='{random.randint(0,W)}' cy='{random.randint(0,180)}' r='{random.choice([.6,.8,1.1])}' fill='#fff' opacity='{random.choice([.3,.5,.7])}'/>" for _ in range(40))
    body, L, ground = draw(W, H, g)
    gr = ground or f"<rect y='{g}' width='{W}' height='{H-g}' fill='{SIL}'/>"
    open(os.path.join(OUT, name + ".svg"), "w").write(svg(W, H, base + body + gr + lights(L), d))

def d_oil(W, H, g):
    L = []; s = ""
    # derrick
    x = 520; s += f"<path d='M{x} {g} L{x+38} 120 L{x+76} {g}' fill='none' stroke='{SIL}' stroke-width='6'/><path d='M{x+38} 120 V96' stroke='{SIL}' stroke-width='5'/>"
    for k in range(9):
        y = g - k * 34; a = (g - y) / (g - 120) * 38
        s += f"<line x1='{x+a}' y1='{y}' x2='{x+76-a}' y2='{y}' stroke='{SIL}' stroke-width='3'/><line x1='{x+a}' y1='{y}' x2='{x+76-((g-y+34)/(g-120)*38)}' y2='{y-34}' stroke='{SIL}' stroke-width='2'/>"
    L += [(x + 38, 96), (x + 22, 300), (x + 54, 300)]
    # pumpjacks
    for px, sc in [(120, 1.0), (330, .75)]:
        s += f"<g transform='translate({px} {g}) scale({sc})'><path d='M0 0 L40 -110 L80 0' fill='none' stroke='{SIL}' stroke-width='9'/><path d='M-60 -122 L150 -106 L150 -92 L-60 -108Z' fill='{SIL}'/><path d='M-78 -150 q-26 30 0 70 l22 -4 q-18 -30 0 -62z' fill='{SIL}'/><line x1='-70' y1='-90' x2='-70' y2='0' stroke='{SIL}' stroke-width='3'/><circle cx='132' cy='-40' r='26' fill='{SIL}'/><line x1='132' y1='-40' x2='150' y2='-98' stroke='{SIL}' stroke-width='7'/><rect x='100' y='-14' width='70' height='14' fill='{SIL}'/></g>"
        L.append((px + 40 * sc, g - 112 * sc))
    for tx in (640, 712):
        s += tank(tx, 60, 64, g, L)
    return s, L, None

def d_plant(W, H, g):
    L = []; s = ""
    for x, w, h in [(60, 26, 260), (110, 30, 300), (600, 28, 280)]:
        s += stack(x, w, h, g, L)
        s += f"<path d='M{x+w/2} {g-h-6} c20 -30 60 -40 70 -80 c10 -30 50 -40 80 -50' fill='none' stroke='#C9B8A8' stroke-opacity='.22' stroke-width='22' stroke-linecap='round'/>"
    s += f"<path d='M170 {g} V250 L250 210 V250 L330 210 V250 L410 210 V{g}Z' fill='{SIL}'/><rect x='410' y='230' width='170' height='{g-230}' fill='{SIL}'/>"
    for r in range(4):
        for c in range(9):
            if random.random() < .55: L.append((182 + c * 26, 280 + r * 32))
            if c < 6 and random.random() < .6: L.append((426 + c * 26, 262 + r * 34))
    s += column(660, 34, 260, g, L) + tank(720, 70, 70, g, L)
    ground = f"<rect y='{g}' width='{W}' height='{H-g}' fill='url(#wt)'/>" + "".join(f"<rect x='{x-1}' y='{g+6}' width='2' height='{random.randint(12,50)}' fill='{LIT}' opacity='.25'/>" for x, y in L[::2])
    return s, L, ground

def tower(x, g, h, sc=1.0):
    w = 60 * sc; top = g - h
    s = f"<path d='M{x-w/2} {g} L{x-w*.12} {top+h*.32} L{x} {top} L{x+w*.12} {top+h*.32} L{x+w/2} {g}' fill='none' stroke='{SIL}' stroke-width='{3*sc+1}'/>"
    for k in range(7):
        y1 = g - k * h * .1; y2 = y1 - h * .1
        a1 = w / 2 - (g - y1) / (h * .68) * w * .38; a2 = w / 2 - (g - y2) / (h * .68) * w * .38
        if y2 > top + h * .32: s += f"<line x1='{x-a1}' y1='{y1}' x2='{x+a2}' y2='{y2}' stroke='{SIL}' stroke-width='{1.4*sc}'/><line x1='{x+a1}' y1='{y1}' x2='{x-a2}' y2='{y2}' stroke='{SIL}' stroke-width='{1.4*sc}'/>"
    for yy, ww in [(top + h * .2, w * 1.3), (top + h * .34, w * 1.6)]:
        s += f"<path d='M{x-ww/2} {yy} H{x+ww/2} L{x} {yy-h*.06}Z' fill='none' stroke='{SIL}' stroke-width='{2.4*sc}'/>"
    return s, [(x - w * .65, top + h * .34), (x + w * .65, top + h * .34), (x - w * .8 * .8, top + h * .2), (x + w * .8 * .8, top + h * .2)]

def d_power(W, H, g):
    s = ""; L = []; arms = []
    for x, h, sc in [(110, 340, 1.25), (360, 250, .95), (560, 190, .72), (700, 150, .56), (790, 124, .46)]:
        t, a = tower(x, g, h, sc); s += t; arms.append(a); L.append((x, g - h))
    for i in range(len(arms) - 1):
        for j in range(4):
            (x1, y1), (x2, y2) = arms[i][j], arms[i + 1][j]
            s += f"<path d='M{x1} {y1} Q{(x1+x2)/2} {max(y1,y2)+26} {x2} {y2}' fill='none' stroke='{SIL}' stroke-width='1.3'/>"
    s += f"<path d='M0 {g} Q200 {g-30} 400 {g-12} T800 {g-20} V{g}Z' fill='{SIL}'/>"
    return s, L[:2], None

def d_infra(W, H, g):
    s = ""; L = []; y = 300
    s += f"<rect x='0' y='{y}' width='{W}' height='12' fill='{SIL}'/>"
    for x0 in (0, 260, 520):
        pts = f"M{x0} {y} Q{x0+130} {y-150} {x0+260} {y}"
        s += f"<path d='{pts}' fill='none' stroke='{SIL}' stroke-width='8'/>"
        for k in range(1, 10):
            xx = x0 + k * 26; t = k / 10; yy = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y - 150) + t * t * y
            s += f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{y}' stroke='{SIL}' stroke-width='2.4'/><line x1='{xx}' y1='{yy}' x2='{xx+26}' y2='{y}' stroke='{SIL}' stroke-width='1.4'/>"
        s += f"<rect x='{x0-10}' y='{y}' width='22' height='{g-y+40}' fill='{SIL}'/>"
    L += [(x, y + 6) for x in range(20, W, 40)]
    ground = f"<rect y='{g-30}' width='{W}' height='{H-g+30}' fill='url(#wt)'/>" + "".join(f"<rect x='{x-1}' y='{g-24}' width='2' height='{random.randint(20,60)}' fill='{LIT}' opacity='.28'/>" for x, _ in L)
    return s, L, ground

def d_lines(W, H, g):  # for direction card 3 (документация/ПНР)
    s, L, gr = d_power(W, H, g); return s, L, gr

# ---------- light blueprint cards ----------
def blueprint(name, extra):
    W, H = 800, 500
    d = "<linearGradient id='bp' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#F4F7FB'/><stop offset='1' stop-color='#D9E3EF'/></linearGradient><filter id='sh' x='-20%' y='-20%' width='140%' height='140%'><feDropShadow dx='0' dy='10' stdDeviation='12' flood-color='#142B46' flood-opacity='.22'/></filter>"
    grid = "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='{H}' stroke='#142B46' stroke-opacity='{.09 if x%100==0 else .04}'/>" for x in range(0, W, 20)) + "".join(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#142B46' stroke-opacity='{.09 if y%100==0 else .04}'/>" for y in range(0, H, 20))
    open(os.path.join(OUT, name + ".svg"), "w").write(svg(W, H, f"<rect width='{W}' height='{H}' fill='url(#bp)'/>{grid}{extra}", d))

PLAN = "<g fill='none' stroke='#142B46' stroke-width='3'><rect x='300' y='80' width='420' height='300'/><path d='M300 230 H520 M520 80 V380 M620 230 H720'/><path d='M430 230 v-40 M560 380 v-50' stroke-width='2'/></g><g fill='none' stroke='#142B46' stroke-width='1.5' stroke-opacity='.7'><path d='M300 50 H720 M300 42 v16 M520 42 v16 M720 42 v16'/><path d='M760 80 V380 M752 80 h16 M752 230 h16 M752 380 h16'/></g><g font-family='monospace' font-size='15' fill='#142B46' fill-opacity='.75'><text x='400' y='44'>6000</text><text x='610' y='44'>4200</text><text x='778' y='160' transform='rotate(90 778 160)'>3600</text></g><rect x='440' y='230' width='60' height='6' fill='#F07818'/><g fill='none' stroke='#F07818' stroke-width='3'><rect x='540' y='120' width='70' height='60' stroke-dasharray='8 5'/></g><text x='548' y='204' font-family='monospace' font-size='14' fill='#A84E08'>+3,15 м²</text>"
PENCIL = "<g transform='translate(250 420) rotate(-38)' filter='url(#sh)'><rect x='0' y='-11' width='300' height='22' rx='3' fill='#F07818'/><rect x='0' y='-11' width='300' height='7' fill='#FF9A48'/><rect x='-26' y='-11' width='28' height='22' fill='#C9D3E0'/><rect x='-40' y='-11' width='16' height='22' rx='4' fill='#E0675A'/><path d='M300 -11 L346 0 L300 11Z' fill='#F2D3A8'/><path d='M332 -3.5 L346 0 L332 3.5Z' fill='#142B46'/></g>"
ACT = "<g filter='url(#sh)' transform='translate(120 70) rotate(-4)'><rect width='330' height='380' rx='4' fill='#fff'/><rect x='24' y='24' width='160' height='12' fill='#142B46'/><rect x='24' y='46' width='110' height='8' fill='#8A97A8'/>" + \
      "".join(f"<rect x='24' y='{84+i*30}' width='282' height='1.5' fill='#DDE3EA'/><rect x='24' y='{94+i*30}' width='{random.Random(i).randint(90,170)}' height='7' fill='#C9D3E0'/><rect x='{246}' y='{94+i*30}' width='56' height='7' fill='{'#F07818' if i in (2,5) else '#8A97A8'}'/>" for i in range(8)) + \
      "<g transform='translate(190 300) rotate(-12)'><rect x='-14' y='-6' width='152' height='52' rx='8' fill='none' stroke='#F07818' stroke-width='4'/><text x='62' y='27' text-anchor='middle' font-family='Arial' font-weight='800' font-size='16' fill='#F07818' letter-spacing='2'>ПРОВЕРЕНО</text></g></g>"
def roll(x, y, w, r):
    return f"<g filter='url(#sh)'><rect x='{x}' y='{y-r}' width='{w}' height='{2*r}' fill='#F7FAFD'/><rect x='{x}' y='{y-r}' width='{w}' height='{r*.5}' fill='#fff'/><rect x='{x}' y='{y+r*.5}' width='{w}' height='{r*.5}' fill='#E3E9F1'/><ellipse cx='{x+w}' cy='{y}' rx='{r*.38}' ry='{r}' fill='#E8EEF5' stroke='#C9D3E0'/><ellipse cx='{x+w}' cy='{y}' rx='{r*.2}' ry='{r*.55}' fill='none' stroke='#AEBBCB'/><ellipse cx='{x+w}' cy='{y}' rx='{r*.07}' ry='{r*.2}' fill='#AEBBCB'/>" + \
           "".join(f"<line x1='{x+20+k*36}' y1='{y-r+6}' x2='{x+20+k*36}' y2='{y+r-6}' stroke='#142B46' stroke-opacity='.12'/>" for k in range(int(w/36))) + "</g>"


def sld():
    n = "#142B46"
    g = f"<g fill='none' stroke='{n}' stroke-width='3'>"
    g += "<line x1='380' y1='70' x2='380' y2='120'/><circle cx='380' cy='140' r='22'/><circle cx='380' cy='170' r='22'/>"
    g += "<line x1='380' y1='192' x2='380' y2='230'/><rect x='366' y='230' width='28' height='28'/><line x1='370' y1='234' x2='390' y2='254'/><line x1='380' y1='258' x2='380' y2='290'/>"
    g += "<line x1='250' y1='290' x2='720' y2='290' stroke-width='6'/>"
    for x in (290, 410, 530, 650):
        g += f"<line x1='{x}' y1='290' x2='{x}' y2='320'/><rect x='{x-12}' y='320' width='24' height='24'/><line x1='{x}' y1='344' x2='{x}' y2='400'/><path d='M{x-10} 400 h20 l-10 16z' fill='{n}'/>"
    g += "</g><g font-family='monospace' font-size='14' fill='#142B46' fill-opacity='.8'><text x='412' y='160'>Т1 10/0,4 кВ</text><text x='404' y='250'>QF1</text><text x='600' y='282'>0,4 кВ</text>"
    for i, x in enumerate((290, 410, 530, 650)):
        g += f"<text x='{x+16}' y='338'>QF{i+2}</text><text x='{x-14}' y='440'>Гр.{i+1}</text>"
    g += "</g><g fill='none' stroke='#F07818' stroke-width='3'><rect x='510' y='308' width='42' height='50' rx='4' stroke-dasharray='7 5'/></g><text x='560' y='372' font-family='monospace' font-size='13' fill='#A84E08'>Rиз ✓</text>"
    sheet = "<g filter='url(#sh)' transform='translate(60 150) rotate(-5)'><rect width='190' height='250' rx='4' fill='#fff'/><rect x='16' y='16' width='110' height='10' fill='#142B46'/><path d='M150 14 l-10 18 h9 l-5 16 14-22 h-9 l5-12z' fill='#F07818'/>" + "".join(f"<rect x='16' y='{50+i*22}' width='158' height='1.4' fill='#DDE3EA'/><rect x='16' y='{58+i*22}' width='{60+(i*23)%60}' height='6' fill='#C9D3E0'/><rect x='140' y='{58+i*22}' width='34' height='6' fill='#8A97A8'/>" for i in range(8)) + "</g>"
    return g + sheet

if __name__ == "__main__":
    hero()
    scene("obj-oil", d_oil, 2); scene("obj-plant", d_plant, 3); scene("obj-power", d_power, 4); scene("obj-infra", d_infra, 5); blueprint("dir-pnr", sld())
    blueprint("dir-smeta", PLAN + PENCIL)
    blueprint("dir-ks2", roll(430, 330, 330, 52) + roll(470, 210, 300, 44) + ACT)
    print(sorted(os.listdir(OUT)))
