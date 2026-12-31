"""Overlays for "2027 video.mov" in the style of the user's reference reel.

Two transparent layers (1920x1080), both on the CUT timeline (keep.json):
  back/index.html  big kinetic words that sit BEHIND the person (a person mask puts him back on top)
  index.html       captions (black pill, one yellow keyword), 3D icons, white chips, white cards
Times in this file are ORIGINAL video seconds; cut() maps them.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = json.load(open(os.path.join(HERE, 'keep.json')))
CHUNKS = json.load(open(os.path.join(HERE, 'w2.json')))
L = round(sum(b - a for a, b in KEEP), 3)


def cut(t):
    acc = 0.0
    for a, b in KEEP:
        if t < a:
            return acc
        if t <= b:
            return acc + (t - a)
        acc += b - a
    return acc


from captions import CAP  # Hinglish caption lines per 7 s chunk

KW = {'2027', 'CONTENT', 'CREATION', 'GOALS', 'GOAL', 'SKILL', 'SKILLS', 'AI', 'AUTOMATION', 'WORKSHOP', 'FOLLOWERS', 'INCOME',
      'LAKH', '\u20b91', 'SYSTEM', 'VIRAL', 'PORTFOLIO', 'VISIBLE', 'VALUABLE', 'KNOWLEDGE', 'TALENT', 'UPLOAD', 'RECORD',
      'CONFIDENCE', 'PERSONALITY', 'NETWORK', 'COMMUNICATION', 'BRANDING', 'SELL', 'DELAY', 'WASTE', 'GOLDEN', 'CHANCE', 'JAIPUR',
      'EVENT', 'INVITE', 'BLAST', 'GROW', 'WHATSAPP', 'SUBSCRIBE', 'NEGATIVITY', 'MEHNAT', 'ZERO', 'POWER', 'SOCIAL', 'MEDIA',
      'DECEMBER', 'NEW', 'YEAR', 'FAME', 'PAISA', 'GHAR', 'GAADI', 'REEL', 'VIDEOS', 'DAILY', 'CHALLENGE', 'FOUNDERS', 'GYM',
      'HINDI', 'ENGLISH', 'MATHS', 'FINANCE', 'PRODUCT', 'SERVICES', 'EBOOK', 'WEBINAR', 'BATCHES', 'HAZAARON', 'HOUSEWIVES',
      'TOOLS', 'PLATFORM', 'LIFE', 'CHANGE', 'RACE', 'GHANTA', 'BAHANE', 'TIME', 'PROVEN', 'HAPPY', '365', '10,000', '5,000', '500',
      '10K,', '20K', '30K,', '40K', '23', '100', '2026', '5-6', '2-3', 'MONTH', 'START', 'ACHIEVE', 'PLAN'}

H, J, BH, BJ = [], [], [], []
SFX = []
def ft(s, f, t_, t, j=None): (J if j is None else j).append('tl.fromTo("%s",%s,%s,%.3f);' % (s, f, t_, t))
def tt(s, t_, t, j=None): (J if j is None else j).append('tl.to("%s",%s,%.3f);' % (s, t_, t))
def clip(i, a, b, inner, h=None):
    (H if h is None else h).append('<div id="%s" class="clip" data-start="%.3f" data-duration="%.3f">%s</div>' % (i, a, max(0.1, b - a), inner))

# ---------------- captions ----------------
# Phrases come from captions.py; their timing comes from aligning their words to the
# word timestamps of the CUT voice track (wcut.json, cut-timeline seconds).
from rapidfuzz import fuzz
from indic_transliteration import sanscript

def norm(w):
    if re.search('[\u0900-\u097F]', w):
        w = sanscript.transliterate(w, sanscript.DEVANAGARI, sanscript.ITRANS)
    w = re.sub('[^a-z0-9]', '', w.lower())
    for a, b in (('aa', 'a'), ('ee', 'i'), ('ii', 'i'), ('oo', 'u'), ('uu', 'u'), ('w', 'v'), ('z', 'j'), ('q', 'k'), ('ph', 'f'), ('h', ''), ('y', 'i'), ('m', 'n'), ('e', 'i'), ('o', 'u'), ('c', 'k')):
        w = w.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', w)

def split_phrases(x):
    words = x.split(); groups = []; g = []
    for w in words:
        if g and (len(g) >= 4 or len(' '.join(g + [w])) > 24):
            groups.append(g); g = []
        g.append(w)
    if g:
        groups.append(g)
    if len(groups) > 1 and len(groups[-1]) == 1 and len(groups[-1][0]) < 6:
        last = groups.pop(); groups[-1] += last
    return groups

phr = []  # [start, end, words] in CUT seconds
for a in sorted(CAP):
    for x in CAP[a]:
        for g in split_phrases(x):
            phr.append([None, None, g])
ctok = [(pi, norm(w)) for pi, (_, _, g) in enumerate(phr) for w in g]
WT = json.load(open(os.path.join(HERE, 'wcut.json')))
wtok = [(t0, t1, norm(w)) for t0, t1, w in WT]
n, m = len(ctok), len(wtok)
import numpy as np
GAP = -0.45
S = np.zeros((n + 1, m + 1)); S[1:, 0] = GAP * np.arange(1, n + 1); S[0, 1:] = GAP * np.arange(1, m + 1)
P = np.zeros((n + 1, m + 1), np.int8)
for i in range(1, n + 1):
    ci = ctok[i - 1][1]
    for j in range(1, m + 1):
        sim = fuzz.ratio(ci, wtok[j - 1][2]) / 100 if ci and wtok[j - 1][2] else 0
        d = S[i - 1, j - 1] + (2 * sim - 1 if sim > 0.45 else -0.7)
        u = S[i - 1, j] + GAP; l = S[i, j - 1] + GAP
        if d >= u and d >= l: S[i, j] = d; P[i, j] = 0
        elif u >= l: S[i, j] = u; P[i, j] = 1
        else: S[i, j] = l; P[i, j] = 2
i, j = n, m; match = {}
while i > 0 and j > 0:
    if P[i, j] == 0:
        match[i - 1] = j - 1; i -= 1; j -= 1
    elif P[i, j] == 1: i -= 1
    else: j -= 1
for ti, (pi, _) in enumerate(ctok):
    if ti in match:
        t0, t1, _ = wtok[match[ti]]
        if phr[pi][0] is None: phr[pi][0] = t0
        phr[pi][1] = t1
# phrases with no matched word: place them between their neighbours
known = [k for k, p in enumerate(phr) if p[0] is not None]
for k, p in enumerate(phr):
    if p[0] is None:
        prev = max([q for q in known if q < k], default=None); nxt = min([q for q in known if q > k], default=None)
        a0 = phr[prev][1] if prev is not None else 0.0; b0 = phr[nxt][0] if nxt is not None else L
        p[0], p[1] = a0, max(a0 + 0.6, b0)
# opening seconds: the recogniser translated them to English, so set them from the voice track by hand
OPEN = {0: 0.15, 1: 2.74, 2: 4.16, 3: 5.82, 4: 6.6, 5: 7.5, 6: 8.5}
for k, t in OPEN.items():
    phr[k][0] = t; phr[k][1] = OPEN.get(k + 1, t + 1.2)
for k in range(len(phr)):  # monotonic, readable, no gaps < 0.6 s
    if k and phr[k][0] < phr[k - 1][0]: phr[k][0] = phr[k - 1][0]
    phr[k][1] = max(phr[k][1], phr[k][0] + 0.45)
for k in range(len(phr) - 1):
    if phr[k + 1][0] - phr[k][1] < 1.2: phr[k][1] = phr[k + 1][0]
    phr[k][1] = min(phr[k][1], phr[k + 1][0]) if phr[k + 1][0] > phr[k][0] else phr[k][1]
print('caption words matched: %d of %d' % (len(match), n))
cut_orig = cut
cut = lambda t: t  # captions are already on the cut timeline
for k, (s, e, gg) in enumerate(phr):
    up = [w.upper() for w in gg]
    hi = next((i for i, w in enumerate(up) if w.strip('?!,.\u201c\u201d') in KW), None)
    if hi is None:
        long = max(range(len(up)), key=lambda i: len(up[i]))
        hi = long if len(up[long]) >= 5 else None
    html = ' '.join('<b>%s</b>' % w if i == hi else w for i, w in enumerate(up))
    cs, ce = cut(s), cut(e)
    if ce - cs < 0.3:
        ce = cs + 0.5
    clip('cp%d' % k, cs, ce, '<div class="capw"><span class="cap" id="c%d">%s</span></div>' % (k, html))
    ft('#c%d' % k, '{opacity:0,scale:0.86}', '{opacity:1,scale:1,duration:0.16,ease:"back.out(2.2)"}', cs)

cut = cut_orig

# ---------------- back layer: big words behind the person ----------------
ICON = lambda n, x, y, s, r=0: '<img class="ico" src="assets/icons/%s.png" style="left:%dpx;top:%dpx;width:%dpx;" alt="">' % (n, x, y, s)
TILE = lambda c, x, y, s, cls: '<div class="tile %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;font-size:%dpx">%s</div>' % (cls, x, y, s, s, int(s * 0.55), c)
BIG = [
    (0.5, 5.6, ['2027'], [TILE('\u25b6', 300, 245, 110, 'purple'), TILE('\u20b9', 1560, 245, 110, 'green'), ICON('light_bulb', 300, 480, 110, -12), ICON('red_heart', 1560, 480, 110, 10)]),
    (32.4, 36.6, ['CONTENT', 'CREATION'], [ICON('video_camera', 300, 245, 115, -10), ICON('sparkles', 1560, 245, 110)]),
    (63.0, 66.6, ['2027'], [TILE('\u25b6', 300, 245, 110, 'purple'), TILE('\u20b9', 1560, 245, 110, 'green'), ICON('rocket', 1560, 480, 110, 8)]),
    (71.0, 75.6, ['365', 'VIDEOS'], [ICON('spiral_calendar', 300, 245, 115, -8), ICON('movie_camera', 1560, 245, 115, 8)]),
    (91.0, 95.6, ['VISIBLE', '= VALUABLE'], [ICON('gem_stone', 1560, 245, 110, 10)]),
    (132.8, 137.2, ['\u20b91 LAKH'], [ICON('money_bag', 300, 245, 115, -10), TILE('\u20b9', 1560, 245, 110, 'green')]),
    (161.5, 166.0, ['SKILL +', 'SYSTEM'], [ICON('light_bulb', 300, 245, 110, -10), ICON('chart_increasing', 1560, 245, 115, 6)]),
    (198.0, 202.6, ['AI'], [ICON('robot', 300, 245, 115, -8), ICON('sparkles', 1560, 245, 110)]),
    (238.5, 243.0, ['SOCIAL', 'MEDIA'], [TILE('\u25b6', 300, 245, 110, 'purple'), ICON('red_heart', 1560, 245, 110, 10), TILE('\u20b9', 1560, 480, 100, 'green')]),
    (259.5, 264.2, ['GOLDEN', 'CHANCE'], [ICON('trophy', 300, 245, 115, -8), ICON('sparkles', 1560, 245, 110)]),
    (335.5, 339.2, ['2027'], [ICON('fire', 300, 245, 115, -8), ICON('rocket', 1560, 245, 115, 10)]),
    (418.7, 999, ['HAPPY NEW YEAR', '2027'], [ICON('party_popper', 300, 245, 115, -12), ICON('sparkles', 1560, 245, 115)]),
]
MASK_SPANS = []
for n, (a, b, words, icons) in enumerate(BIG):
    A, B = cut(a), min(L, cut(b))
    MASK_SPANS.append([round(A, 3), round(B, 3)])
    two = len(words) > 1
    text = ' '.join(words); fs = int(min(215, 1560 / (0.47 * len(text))))
    rows = '<div class="bw" style="font-size:%dpx"><span>%s</span></div>' % (fs, text)
    clip('bg%d' % n, A, B, '<div class="bigw" id="bw%d">%s</div>' % (n, rows), BH)
    ft('#bw%d' % n, '{opacity:0,y:36}', '{opacity:1,y:0,duration:0.55,ease:"power3.out"}', A, BJ)
    tt('#bw%d' % n, '{opacity:0,y:-30,duration:0.35,ease:"power2.in"}', B - 0.36, BJ) if b < 999 else None
    SFX.append((A, 'whoosh'))
    # 3D icons sit in FRONT (they float beside the word)
    clip('bi%d' % n, A, B, '<div class="icons" id="bi%d">%s</div>' % (n, ''.join(icons)))
    ft('#bi%d > *' % n, '{opacity:0,scale:0.3}', '{opacity:1,scale:1,duration:0.45,ease:"back.out(2.4)",stagger:0.08}', A + 0.15)
    J.append('tl.to("#bi%d > *",{y:-14,duration:1.1,ease:"sine.inOut",yoyo:true,repeat:%d,stagger:0.2},%.3f);' % (n, max(1, int((B - A) / 1.1) - 1), A + 0.6))
    if b < 999:
        tt('#bi%d' % n, '{opacity:0,duration:0.3}', B - 0.32)

# ---------------- front graphics ----------------
CHIP_X, CHIP_Y, CHIP_STEP = 1260, 390, 84
def chips(a, b, items, hi=None, sfx=True, y0=None):
    y0 = CHIP_Y if y0 is None else y0
    A, B = cut(a[0]) if isinstance(a, tuple) else cut(a), cut(b)
    starts = a if isinstance(a, tuple) else tuple(a + 0.9 * i for i in range(len(items)))
    n = len(H)
    inner = ''.join('<div class="chip%s" id="ch%d_%d" style="left:%dpx;top:%dpx">%s</div>' % (' hi' if i == hi else '', n, i, CHIP_X, y0 + i * CHIP_STEP, it) for i, it in enumerate(items))
    clip('chw%d' % n, cut(starts[0]), B, inner)
    for i, t in enumerate(starts):
        ft('#ch%d_%d' % (n, i), '{opacity:0,x:40}', '{opacity:1,x:0,duration:0.4,ease:"power3.out"}', cut(t))
        if sfx:
            SFX.append((cut(t), 'pop'))
    tt('#chw%d > .chip' % n, '{opacity:0,scale:0.8,duration:0.25,stagger:0.04}', B - 0.4)

def card(a, b, inner, x=1190, y=200, w=600, sfx='soft', cls=''):
    A, B = cut(a), cut(b); n = len(H)
    clip('cdw%d' % n, A, B, '<div class="card %s" id="cd%d" style="left:%dpx;top:%dpx;width:%dpx">%s</div>' % (cls, n, x, y, w, inner))
    ft('#cd%d' % n, '{opacity:0,y:30,scale:0.92}', '{opacity:1,y:0,scale:1,duration:0.5,ease:"back.out(1.6)"}', A)
    tt('#cd%d' % n, '{opacity:0,y:20,duration:0.3}', B - 0.32)
    if sfx:
        SFX.append((A, sfx))
    return '#cd%d' % n

def bubble(a, b, text, x=1180, y=150):
    A, B = cut(a), cut(b); n = len(H)
    clip('bbw%d' % n, A, B, '<div class="bubble" id="bb%d" style="left:%dpx;top:%dpx"><div class="q">?</div>%s</div>' % (n, x, y, text))
    ft('#bb%d' % n, '{opacity:0,scale:0.5,transformOrigin:"20% 100%"}', '{opacity:1,scale:1,duration:0.45,ease:"back.out(2.4)"}', A)
    tt('#bb%d' % n, '{opacity:0,scale:0.8,duration:0.25}', B - 0.27)
    SFX.append((A, 'pop'))

def counter(sel, t, to, dur, loc='en-IN', pre=''):
    J.append('(function(){var o={v:0},el=document.querySelector("%s");if(el)tl.to(o,{v:%d,duration:%.2f,ease:"power2.out",onUpdate:function(){el.textContent="%s"+Math.round(o.v).toLocaleString("%s");}},%.3f);})();' % (sel, to, dur, pre, loc, cut(t)))

IMG = lambda n, s=56: '<img src="assets/icons/%s.png" style="width:%dpx;height:%dpx" alt="">' % (n, s, s)

chips((24.5, 26.0, 33.3), 41.0, ['\U0001f3e0 Ghar', '\U0001f697 Gaadi', '\u2705 Content Creation'], hi=2)
chips((46.0, 47.6, 49.4), 55.0, ['Confidence \u2197', 'Paisa \u2197', 'Naam & Fame \u2197'])
c = card(76.0, 84.0, '<div class="row1">%s<div><div class="t1">PORTFOLIO</div><div class="t2">READY HO JAYEGA \u2705</div></div></div>' % IMG('trophy', 84))
bubble(77.0, 79.6, 'FAYDA KYA<br>HOGA?', 1250, 470)
chips((105.5, 108.5, 113.5, 115.6, 117.0, 119.4), 126.0, ['\U0001f4aa Gym', '\U0001f3a5 Daily Vlog', '\U0001f5e3 Hindi', '\U0001f524 English', '\u2797 Maths', '\U0001f4b9 Finance'])
c = card(128.0, 132.6, '<div class="row1"><div class="tile green sm">\u20b9</div><div><div class="t2">365 DIN \u00d7 1 REEL</div><div class="money" id="m1">\u20b90</div><div class="t2">PER MONTH POSSIBLE</div></div></div>', sfx='cash')
counter('#m1', 128.4, 100000, 1.6, pre='\u20b9')
chips((140.3, 141.6, 142.8, 144.5), 147.5, ['Communication \u2197', 'Confidence \u2197', 'Personality \u2197', 'Network \u2197'])
bubble(148.0, 151.0, 'SOCIAL MEDIA<br>SE PAISA?', 1250, 200)
c = card(154.0, 161.3, '<div class="t2">EXAMPLE</div><div class="line" id="e1">\U0001f465 10,000 FOLLOWERS</div><div class="line" id="e2">\U0001f4e6 + 1 PRODUCT</div><div class="line hi" id="e3">\U0001f4b0 5,000 SALES</div>')
for i, t in ((1, 155.0), (2, 157.5), (3, 159.0)):
    ft('#e%d' % i, '{opacity:0,x:20}', '{opacity:1,x:0,duration:0.35,ease:"power3.out"}', cut(t)); SFX.append((cut(t), 'pop'))
c = card(170.5, 182.0, '<div class="row1"><div class="tile green sm">\u20b9</div><div><div class="t2">SIRF 500 FOLLOWERS</div><div class="money" id="m2">\u20b90</div><div class="t2">PER MONTH</div></div></div>', sfx='cash')
counter('#m2', 175.5, 100000, 1.6, pre='\u20b9')
chips((189.0, 190.5, 191.6, 192.8), 196.0, ['\U0001f6e0 Services', '\U0001f4d8 eBook', '\U0001f4bb Webinar', '\U0001f534 Live Workshop'], hi=3)
c = card(209.5, 216.5, '<div class="row1">%s<div><div class="t2">5-6 GHANTE KA KAAM</div><div class="t1">\u26a1 MINUTES MEIN</div><div class="t2">WITH AI AUTOMATION</div></div></div>' % IMG('robot', 90))
WS = '<div class="ws">%s<div><div class="ws7">7 DAYS</div><div class="wsl">LIVE WORKSHOP</div></div></div>' % IMG('spiral_calendar', 92)
c = card(217.5, 231.0, WS + '<div class="sep"></div><div class="line" id="w1">\u2705 <span id="nb">0</span> BATCHES COMPLETE</div><div class="line" id="w2">\U0001f465 HAZAARON MEMBERS</div>', sfx='cash', w=560)
counter('#nb', 220.0, 23, 1.2, 'en-US'); ft('#w1', '{opacity:0}', '{opacity:1,duration:0.3}', cut(219.8)); ft('#w2', '{opacity:0}', '{opacity:1,duration:0.3}', cut(225.0))
c = card(231.5, 238.3, '<div class="row1">%s<div><div class="t2">STUDENTS KE FOLLOWERS</div><div class="money dark" id="fk">10K</div></div></div>' % IMG('chart_increasing', 90))
J.append(''.join('tl.set("#fk",{textContent:"%s"},%.3f);' % (v, cut(t)) for v, t in (('20K', 234.6), ('30K', 236.0), ('40K+', 237.4))))
chips((271.5, 273.3, 274.5, 275.8), 287.0, ['\U0001f3a5 Content Creation', '\U0001f916 AI Tools', '\U0001f4f1 Platform Growth', '\U0001f4b0 Income'], hi=3, y0=400)
c = card(266.5, 287.0, WS, x=1260, y=170, w=460, sfx=None)
chips((294.0, 296.0, 298.5), 301.5, ['\u2705 Achhe log follow karo', '\u2705 Achhi circle', '\u274c Negativity'])
c = card(311.5, 330.0, '<div class="t2">2026 \u2022 JAIPUR</div><div class="t1 big">LIVE EVENT \U0001f389</div><div class="sep"></div><div class="line" id="j1">\U0001f465 100 LOG \u2022 2 DIN</div><div class="line hi" id="j2">\u2709\ufe0f 2027: AAP BHI INVITED</div>')
ft('#j1', '{opacity:0}', '{opacity:1,duration:0.3}', cut(322.5)); ft('#j2', '{opacity:0}', '{opacity:1,duration:0.3}', cut(325.5)); SFX.append((cut(325.5), 'pop'))
c = card(339.5, 357.0, WS + '<div class="sep"></div><div class="line hi" id="k1">\U0001f4f2 WHATSAPP NUMBER</div><div class="t2" id="k2">DESCRIPTION MEIN \u2193</div>', sfx='cash', w=560)
ft('#k1', '{opacity:0}', '{opacity:1,duration:0.3}', cut(344.0)); ft('#k2', '{opacity:0}', '{opacity:1,duration:0.3}', cut(345.0))
c = card(378.5, 384.8, '<div class="row1">%s<div><div class="t2">24 GHANTE MEIN SE</div><div class="t1 big">SIRF 1 GHANTA</div></div></div>' % IMG('hourglass_not_done', 90))
bubble(385.0, 388.2, 'TIME NAHI<br>HAI?', 1250, 200)
A, B = cut(393.5), cut(405.0); n = len(H)
clip('sbw', A, B, '<div class="sbtn" id="sb">%s<span id="sbt">SUBSCRIBE</span></div>' % IMG('bell', 60))
ft('#sb', '{opacity:0,scale:0.6}', '{opacity:1,scale:1,duration:0.45,ease:"back.out(2.2)"}', A)
J.append('tl.to("#sb",{scale:0.92,duration:0.12,yoyo:true,repeat:1},%.3f);tl.set("#sb",{backgroundColor:"#2b2b2b"},%.3f);tl.set("#sbt",{textContent:"SUBSCRIBED \u2713"},%.3f);' % (cut(396.5), cut(396.62), cut(396.62)))
tt('#sb', '{opacity:0,duration:0.3}', B - 0.32); SFX.append((A, 'soft')); SFX.append((cut(396.5), 'pop'))
c = card(405.5, 418.6, WS + '<div class="sep"></div><div class="line">\u2705 PROVEN SYSTEM</div><div class="line hi" id="z1">\U0001f4f2 WHATSAPP KARO</div>', sfx='cash', w=560)
ft('#z1', '{opacity:0}', '{opacity:1,duration:0.3}', cut(413.5))
json.dump(sorted(SFX), open(os.path.join(HERE, 'sfx.json'), 'w'))
json.dump(MASK_SPANS, open(os.path.join(HERE, 'mask_spans.json'), 'w'))

fonts = open(os.path.join(HERE, 'assets/fonts/m.css')).read()
css = open(os.path.join(HERE, 'style.css')).read()
def page(hs, js, path, dur=None, key='tl'):
    dur = L if dur is None else dur
    html = f'''<!doctype html>
<html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{fonts}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{chr(10).join(hs)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = {key};
</script></body></html>'''
    open(path, 'w').write(html)
page(H, J, os.path.join(HERE, 'index.html'))
os.makedirs(os.path.join(HERE, 'back'), exist_ok=True)
page(BH, BJ, os.path.join(HERE, 'back', 'index.html'))
# split the front layer into time slices (a full-length page stalls the renderer at start-up)
NP = 4; D = L / NP
for k in range(NP):
    S0, S1 = k * D, min(L, (k + 1) * D)
    hs = []
    for h in H:
        m = re.search(r'data-start="([0-9.]+)" data-duration="([0-9.]+)"', h)
        a, d = float(m.group(1)), float(m.group(2))
        if a + d <= S0 or a >= S1:
            continue
        na = max(a, S0); ne = min(a + d, S1)
        hs.append(h.replace(m.group(0), 'data-start="%.3f" data-duration="%.3f"' % (na - S0, ne - na)))
    js = J + ['const full = tl;', 'window.__part = gsap.timeline({ paused: true }).add(full.tweenFromTo(%.3f, %.3f, { ease: "none" }));' % (S0, S1)]
    page(hs, js, os.path.join(HERE, 'front_p%d.html' % k), dur=round(S1 - S0, 3), key='__part')
print('length', L, 'phrases', len(phr), 'big words', len(BIG), 'sfx', len(SFX))
