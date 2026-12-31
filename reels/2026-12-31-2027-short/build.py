"""Overlay for "365 days content creation challenge" (46 s, 16:9), same look as the 2027 YouTube edit.
All times are on the CUT timeline. Output: index.html (transparent, 1920x1080) + sfx.json.
Head stays below y=280 and around x=970, so big words live in the top band and chips/cards on the right."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
L = 46.16

CAPS = [(0.1, 2.0, "AGAR {2027} MEIN TUMNE"), (2.0, 3.0, "{CONTENT} START NAHI KIYA"), (3.0, 3.9, "TO HO SAKTA HAI TUM"),
 (3.9, 4.7, "APNI {LIFE} KA"), (4.7, 5.5, "SABSE {BADA} MAUKA"), (5.5, 6.1, "{MISS} KAR RAHE HO"),
 (6.1, 7.5, "TUMNE APNE {GOALS} BANAYE HONGE"), (7.5, 8.7, "BADA {PAISA} BANANA HAI"), (8.7, 9.8, "ACCHI {FITNESS} BANANI HAI"),
 (9.8, 11.5, "APNA {BUSINESS} BADA KARNA HAI"), (11.5, 13.0, "LEKIN MERI EK BAAT {YAAD} RAKHNA"), (13.0, 14.8, "APNE {2027} KE JO GOALS HAIN"),
 (14.8, 16.7, "USME {EK CHEEZ} ADD KARNI HAI"), (16.7, 18.9, "{365 DAYS} CONTENT CREATION CHALLENGE"), (18.9, 20.5, "HAR DIN {EK VIDEO} BANAOGE"),
 (20.5, 21.5, "KUCH {NAYA} SEEKHOGE"), (21.5, 22.4, "APNI {KNOWLEDGE}"), (22.4, 23.9, "DUNIYA KE SAATH {SHARE} KAROGE"),
 (23.9, 25.4, "SHURUAAT MEIN {VIEWS} NAHI AAYENGE"), (25.4, 26.0, "{LIKES} NAHI AAYENGE"), (26.0, 26.9, "LEKIN TUM {RUKNA MAT}"),
 (26.9, 28.3, "KYUNKI {365 DIN} KE BAAD"), (28.3, 29.4, "TUM SIRF {CREATOR} NAHI RAHOGE"), (29.4, 31.4, "APNI {DIGITAL IDENTITY} BANA CHUKE HOGE"),
 (31.4, 33.6, "ISLIYE {2027} MEIN APNI ZINDAGI BANAO"), (33.6, 34.8, "APNI {PEHCHAAN} BANAO"), (34.8, 36.0, "IS REEL KO {SAVE} KAR LO"),
 (36.0, 37.1, "{SHARE} KARO DOSTON KO"), (37.1, 38.6, "JO {CONTENT} START KARNA CHAHTE HAIN"), (38.6, 40.2, "AGAR TUM {CHALLENGE} LE RAHE HO"),
 (40.2, 41.9, "{365 DAYS} CONTENT CREATION CHALLENGE"), (41.9, 43.5, "COMMENT MEIN LIKHO {\u201cI AM READY\u201d}"),
 (43.5, 45.2, "AUR PAGE KO {FOLLOW} ZAROOR KAR LO"), (45.2, L, "SAATH MEIN {GROW} KARENGE")]

H, J, SFX = [], [], []
def ft(s, f, t_, t): J.append('tl.fromTo("%s",%s,%s,%.3f);' % (s, f, t_, t))
def tt(s, t_, t): J.append('tl.to("%s",%s,%.3f);' % (s, t_, t))
def clip(i, a, b, inner): H.append('<div id="%s" class="clip" data-start="%.3f" data-duration="%.3f">%s</div>' % (i, a, max(0.1, b - a), inner))

for k, (s, e, t) in enumerate(CAPS):
    html = t.replace('{', '<b>').replace('}', '</b>')
    clip('cp%d' % k, s, e, '<div class="capw"><span class="cap" id="c%d">%s</span></div>' % (k, html))
    ft('#c%d' % k, '{opacity:0,scale:0.86}', '{opacity:1,scale:1,duration:0.16,ease:"back.out(2.2)"}', s)

ICON = lambda n, x, y, s: '<img class="ico" src="assets/icons/%s.png" style="left:%dpx;top:%dpx;width:%dpx" alt="">' % (n, x, y, s)
TILE = lambda c, x, y, s, cls: '<div class="tile %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;font-size:%dpx">%s</div>' % (cls, x, y, s, s, int(s * 0.55), c)
BIG = [(0.15, 2.7, '2027', [TILE('\u25b6', 300, 240, 110, 'purple'), TILE('\u20b9', 1520, 240, 110, 'green'), ICON('light_bulb', 330, 470, 110), ICON('red_heart', 1520, 470, 105)]),
       (4.6, 6.3, 'BADA MAUKA', [ICON('sparkles', 300, 240, 110), ICON('trophy', 1530, 240, 110)]),
       (16.6, 19.0, '365 DAYS CHALLENGE', [ICON('spiral_calendar', 300, 240, 115), ICON('movie_camera', 1530, 240, 115)]),
       (26.0, 28.2, 'RUKNA MAT', [ICON('fire', 300, 240, 110), ICON('rocket', 1530, 240, 110)]),
       (29.4, 31.5, 'DIGITAL IDENTITY', [ICON('gem_stone', 300, 240, 110), ICON('sparkles', 1530, 240, 110)]),
       (31.5, 34.8, 'APNI PEHCHAAN', [ICON('trophy', 300, 240, 110), ICON('rocket', 1530, 240, 110)]),
       (40.2, 42.0, '365 DAYS', [ICON('spiral_calendar', 300, 240, 115), ICON('fire', 1530, 240, 110)])]
for n, (a, b, text, icons) in enumerate(BIG):
    fs = int(min(215, 1560 / (0.47 * len(text))))
    clip('bg%d' % n, a, b, '<div class="bigw" id="bw%d"><div class="bw" style="font-size:%dpx"><span>%s</span></div></div>' % (n, fs, text))
    ft('#bw%d' % n, '{opacity:0,y:36}', '{opacity:1,y:0,duration:0.5,ease:"power3.out"}', a)
    tt('#bw%d' % n, '{opacity:0,y:-24,duration:0.3,ease:"power2.in"}', b - 0.31)
    clip('bi%d' % n, a, b, '<div class="icons" id="bi%d">%s</div>' % (n, ''.join(icons)))
    ft('#bi%d > *' % n, '{opacity:0,scale:0.3}', '{opacity:1,scale:1,duration:0.45,ease:"back.out(2.4)",stagger:0.08}', a + 0.12)
    J.append('tl.to("#bi%d > *",{y:-12,duration:1.0,ease:"sine.inOut",yoyo:true,repeat:%d},%.3f);' % (n, max(1, int((b - a) / 1.0) - 1), a + 0.6))
    tt('#bi%d' % n, '{opacity:0,duration:0.25}', b - 0.27)
    SFX.append((a, 'whoosh'))

CX, CY, STEP = 1330, 330, 86
def chips(starts, end, items, hi=None, y0=CY):
    n = len(H)
    inner = ''.join('<div class="chip%s" id="ch%d_%d" style="left:%dpx;top:%dpx">%s</div>' % (' hi' if i == hi else '', n, i, CX, y0 + i * STEP, it) for i, it in enumerate(items))
    clip('chw%d' % n, starts[0], end, inner)
    for i, t in enumerate(starts):
        ft('#ch%d_%d' % (n, i), '{opacity:0,x:40}', '{opacity:1,x:0,duration:0.4,ease:"power3.out"}', t); SFX.append((t, 'pop'))
    tt('#chw%d > .chip' % n, '{opacity:0,duration:0.25,stagger:0.04}', end - 0.35)

def card(a, b, inner, x=1310, y=300, w=520, sfx='soft'):
    n = len(H)
    clip('cdw%d' % n, a, b, '<div class="card" id="cd%d" style="left:%dpx;top:%dpx;width:%dpx">%s</div>' % (n, x, y, w, inner))
    ft('#cd%d' % n, '{opacity:0,y:30,scale:0.92}', '{opacity:1,y:0,scale:1,duration:0.5,ease:"back.out(1.6)"}', a)
    tt('#cd%d' % n, '{opacity:0,y:20,duration:0.3}', b - 0.32)
    if sfx: SFX.append((a, sfx))

IMG = lambda n, s=80: '<img src="assets/icons/%s.png" style="width:%dpx;height:%dpx" alt="">' % (n, s, s)
card(6.1, 11.4, '<div class="t2">2027 GOALS</div><div class="line" id="g1">\U0001f4b0 Bada paisa</div><div class="line" id="g2">\U0001f4aa Acchi fitness</div><div class="line" id="g3">\U0001f680 Bada business</div>')
for i, t in ((1, 7.5), (2, 8.7), (3, 10.1)):
    ft('#g%d' % i, '{opacity:0,x:20}', '{opacity:1,x:0,duration:0.35,ease:"power3.out"}', t); SFX.append((t, 'pop'))
card(13.0, 16.6, '<div class="row1">%s<div><div class="t2">2027 GOAL LIST MEIN</div><div class="t1">+ EK CHEEZ ADD KARO</div></div></div>' % IMG('light_bulb', 84))
card(18.9, 23.9, '<div class="t2">365 DAYS CHALLENGE</div><div class="line" id="h1">\U0001f3a5 Har din 1 video</div><div class="line" id="h2">\U0001f4da Kuch naya seekho</div><div class="line hi" id="h3">\U0001f30d Knowledge share karo</div>')
for i, t in ((1, 18.9), (2, 20.5), (3, 22.4)):
    ft('#h%d' % i, '{opacity:0,x:20}', '{opacity:1,x:0,duration:0.35,ease:"power3.out"}', t); SFX.append((t, 'pop'))
chips((24.4, 25.4), 26.0, ['\U0001f440 Views kam', '\u2764\ufe0f Likes kam'])
chips((35.4, 36.2, 37.2), 38.6, ['\U0001f516 SAVE karo', '\U0001f4e4 SHARE karo', '\U0001f465 Doston ko bhejo'], hi=1)
card(41.9, 46.16, '<div class="row1">%s<div><div class="t2">COMMENT KARO</div><div class="t1">\u201cI AM READY\u201d</div></div></div><div class="sep"></div><div class="fbtn" id="fb">\u2795 FOLLOW</div>' % IMG('speech_balloon', 84), w=500)
ft('#fb', '{opacity:0,scale:0.7}', '{opacity:1,scale:1,duration:0.4,ease:"back.out(2.2)"}', 44.2); SFX.append((44.2, 'pop'))

# v2 (user request): no pop-up cards/chips, no stickers/icons, no sound effects. Keep captions + big words only.
import re as _re
H[:] = [h for h in H if _re.match(r'<div id="(cp|bg)\d+"', h)]
J[:] = [j for j in J if not _re.search(r'#(bi|ch|cd|g|h|fb)\d', j)]
SFX.clear()
json.dump(sorted(SFX), open(os.path.join(HERE, 'sfx.json'), 'w'))
fonts = open(os.path.join(HERE, 'assets/fonts/m.css')).read()
css = open(os.path.join(HERE, '../2026-12-31-2027-video/style.css')).read() + '\n.fbtn{display:inline-block;padding:12px 26px;border-radius:12px;background:#E5121B;color:#fff;font-weight:800;font-size:30px;letter-spacing:.05em}\n.bigw{top:22px}\n'
html = f'''<!doctype html>
<html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="assets/gsap.min.js"></script>
<style>{fonts}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{L}" data-width="1920" data-height="1080">
{chr(10).join(H)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script></body></html>'''
open(os.path.join(HERE, 'index.html'), 'w').write(html)
print('captions', len(CAPS), 'big', len(BIG), 'sfx', len(SFX))
