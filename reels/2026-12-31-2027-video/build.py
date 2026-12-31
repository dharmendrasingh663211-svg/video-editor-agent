"""Transparent overlay (captions + motion graphics) for "2027 video.mov".

Times below are in the ORIGINAL video's seconds; they are mapped onto the cut
timeline (keep.json = kept intervals after removing long pauses).
Output: index.html (1920x1080, transparent background) -> render as MOV/ProRes 4444
and composite onto the untouched HDR footage (see README).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = json.load(open(os.path.join(HERE, 'keep.json')))
CHUNKS = json.load(open(os.path.join(HERE, 'w2.json')))  # [start, end, [(t0, t1, word), ...]] per 8 s window, 7 s step
L = round(sum(b - a for a, b in KEEP), 3)


def cut(t):
    """original time -> cut-timeline time"""
    acc = 0.0
    for a, b in KEEP:
        if t < a:
            return acc
        if t <= b:
            return acc + (t - a)
        acc += b - a
    return acc


# Captions per 7 s chunk (Hinglish), in speaking order.
CAP = {
0: ["Hi everyone, kaise ho sab?", "aaj hai 31 December", "pata hai aaj kya hai?"],
7: ["aaj saal end hone wala hai", "aur New Year shuru hone wala hai", "sab New Year mein goals plan karte hain"],
14: ["har insaan plan karta hai", "ki is saal goals achieve karunga"],
21: ["mera maanna hai, jo bhi goal ho", "maan lo ghar lena hai, gaadi leni hai"],
28: ["jo bhi goals hain, ek cheez", "jo aapko add karni hai, wo hai", "CONTENT CREATION"],
35: ["ye aisi skill hai", "jo poori life change kar sakti hai"],
42: ["content create karoge to agle 2-3 saal", "enough hain, confidence badhega", "paisa bhi aayega"],
49: ["aur naam, fame bhi milne wala hai", "apni list mein content creation", "zaroor add karna"],
56: ["content creation add karo", "kal se hamara New Year start hai"],
63: ["aane wala hai 2027", "kal se challenge lo, daily", "ek reel banao aur upload karo"],
70: ["kal se start karte hain", "challenge loge to 365 din mein", "365 videos aapke page pe"],
77: ["fayda kya hoga?", "aapka ek accha portfolio", "ready ho jayega"],
84: ["pata nahi kaun si video viral ho jaye", "aur followers badh jayein"],
91: ["jo visible hai, wo valuable hai", "aaj bade founders bhi content bana rahe", "unko social media ki power pata hai"],
98: ["aapke paas jo bhi knowledge hai", "jo lagta hai main sikha sakta hoon", "wo sikhao"],
105: ["gym jaate ho, gym ke videos banao", "ghar pe ho, daily vlogging karo", "apni life dikhao"],
112: ["jo bhi tumhare andar talent hai", "Hindi acchi hai to Hindi sikhao", "English sikhao, Maths sikhao"],
119: ["Finance ki knowledge hai, wo sikhao", "jo bhi aata hai, record karo", "social media pe upload karo"],
126: ["upload karo, main khud bolta hoon", "365 din kaafi hain", "365 din daily ek reel daloge"],
133: ["to har mahine", "\u20b91 lakh income possible hai", "content se communication badhega"],
140: ["confidence badhega, personality badhegi", "log tumhe jaanenge, network banega", "bahut saari cheezein hain"],
147: ["bahut benefits hain", "log poochhte social media se paisa aata hai?", "bilkul aata hai, system chahiye"],
154: ["maan lo 10,000 followers hain", "aur ek product banaya", "jo 5,000 logon ko sell kiya"],
161: ["to matter karta hai", "skill kaun si hai, system hai ki nahi"],
168: ["main aise logon ko jaanta hoon", "jinke 10,000 followers bhi nahi", "mere 500 followers the, tab bhi"],
175: ["main mahine ka \u20b91 lakh bana raha tha", "followers utne matter nahi karte"],
182: ["zyada followers se branding hoti hai", "log aapko jaanne lagte hain", "online kuch bhi sell kar sakte ho"],
189: ["services, eBook sell kar sakte ho", "online webinar, workshop", "main live workshop karta hoon"],
196: ["to yaar delay mat karo", "ye saal waste nahi karna", "aur AI ko add karo"],
203: ["AI seekho, AI automation seekho", "AI se videos kaise bante hain", "main khud AI use kar raha hoon"],
210: ["mera 5-6 ghante ka kaam", "kuch seconds, minutes mein ho jaata hai"],
217: ["isliye main sikhata hoon", "apni 7 Days Workshop mein", "abhi tak 23 batches complete"],
224: ["jo members workshop join karte hain", "hazaaron log join kar chuke hain"],
231: ["jinhone meri class join ki", "aaj unke 10K, 20K followers ho gaye", "30K, 40K followers ho gaye"],
238: ["har mahine achhi income kar rahe hain", "ye hai social media ki power"],
245: ["aaj wo dusron ki help kar rahe hain", "to guys, seriously start karo"],
252: ["isliye bolta hoon"],
259: ["delay mat karo, start karo", "agle 5 saal golden chance hain"],
266: ["main khud create kar raha hoon", "meri team mein bahut housewives hain", "7 Days Workshop mein sikhata hoon"],
273: ["content create karna, AI tools", "platform, income, sab kuch", "workshop mein seekh ke grow kar rahe"],
280: ["hazaaron logon ne workshop join karke", "apni life change ki hai", "to start karo, list mein add karo"],
287: ["list mein content creation add karo", "aur start karo", "aap grow karne wale ho"],
294: ["achhe logon ko follow karo", "achhe logon ke saath raho", "negativity se door raho"],
301: ["sirf likhne se goal poore nahi honge", "mehnat karni padegi, seekhna padega", "maine khud zero se build kiya hai"],
308: ["zero se sab build kiya", "aaj hazaaron members seekh rahe hain", "2026 mein Jaipur mein event kiya"],
315: ["Jaipur event mein family members aaye", "alag-alag city, alag-alag state se"],
322: ["100 logon ka 2 din ka event", "is saal bhi event hoga", "aapko bhi invite karunga"],
329: ["jab bhi hamara event hoga", "mera kehne ka motive hai", "goal list mein content creation add karo"],
336: ["2027 mein isme blast karo", "saath mein grow karenge", "mujhse personally seekhna hai to", "mera 7 Days Workshop aane wala hai"],
343: ["description mein number milega", "WhatsApp message kar do", "meri team proper guide karegi"],
350: ["ye aapki poori life change kar sakta hai"],
357: ["maine start kiya, aaj grow kar raha hoon", "team mein bahut log grow kar rahe hain"],
364: ["ye kaisi skill hai, dekho", "kai creators saalon se content bana rahe hain"],
371: ["car, bada ghar, sab liya", "bahut saare YouTubers hain"],
378: ["is race mein lag jao", "24 ghante mein se 1 ghanta, aadha ghanta", "nikal sakte ho, badi baat nahi"],
385: ["bahane bahut hain, time nahi hai", "reels dekhte ho na? usi time mein"],
392: ["video bana sakte ho", "main aapke saath hoon", "channel pe nahi ho to subscribe karo"],
399: ["bahut saari videos aati rehti hain", "live class, training videos", "workshop join karna hai"],
406: ["kaise followers badhane hain", "\u20b91 lakh per month tak kaise jaana hai", "proven system ke through"],
413: ["WhatsApp message kar do", "team proper guide karegi", "advance mein Happy New Year!"],
420: ["Happy New Year!"],
}

H, J = [], []
def ft(s, f, t_, t): J.append('tl.fromTo("%s",%s,%s,%.3f);' % (s, f, t_, t))
def tt(s, t_, t): J.append('tl.to("%s",%s,%.3f);' % (s, t_, t))
def clip(i, a, b, inner):
    H.append('<div id="%s" class="clip" data-start="%.3f" data-duration="%.3f">%s</div>' % (i, a, max(0.1, b - a), inner))

SFX = []  # (cut time, name)

# ---- captions: spread each chunk's lines over its own words' timing ----
caps = []
for a, b, ws in CHUNKS:
    a = int(round(a))
    lines = CAP.get(a)
    if not lines:
        continue
    times = sorted(w[0] for w in ws if a - 0.1 <= w[0] < a + 7)
    ends = sorted(w[1] for w in ws if a - 0.1 <= w[0] < a + 7)
    if not times:
        continue
    t0, t1 = times[0], max(ends[-1], times[-1] + 0.3)
    tot = sum(len(x) for x in lines)
    acc = 0
    for x in lines:
        f0 = acc / tot; acc += len(x); f1 = acc / tot
        i0 = min(len(times) - 1, int(f0 * len(times)))
        s = times[i0] if f0 > 0 else t0
        e = times[min(len(times) - 1, int(f1 * len(times)))] if f1 < 1 else t1
        caps.append([s, max(e, s + 0.6), x])
for i in range(len(caps) - 1):  # no overlaps, no tiny gaps
    if caps[i + 1][0] - caps[i][1] < 0.5:
        caps[i][1] = caps[i + 1][0]
for k, (s, e, x) in enumerate(caps):
    cs, ce = cut(s), cut(e)
    if ce - cs < 0.25:
        ce = cs + 0.6
    clip('cp%d' % k, cs, ce, '<div class="cap" id="c%d">%s</div>' % (k, x))
    ft('#c%d' % k, '{opacity:0,y:10}', '{opacity:1,y:0,duration:0.2,ease:"power2.out"}', cs)

# ---- motion graphics (right side, away from the face) ----
gi = [0]
def panel(a, b, inner, cls='', sfx='whoosh'):
    gi[0] += 1; i = 'g%d' % gi[0]
    A, B = cut(a), cut(b)
    clip(i + 'w', A, B, '<div class="pnl %s" id="%s">%s</div>' % (cls, i, inner))
    ft('#' + i, '{opacity:0,x:60,scale:0.96}', '{opacity:1,x:0,scale:1,duration:0.55,ease:"power3.out"}', A)
    tt('#' + i, '{opacity:0,x:40,duration:0.35,ease:"power2.in"}', B - 0.37)
    if sfx: SFX.append((A, sfx))
    return i, A
def pop(sel, t, sfx='pop', fromv='{opacity:0,y:18,scale:0.8}'):
    T = cut(t)
    ft(sel, fromv, '{opacity:1,y:0,scale:1,duration:0.4,ease:"back.out(2)"}', T)
    if sfx: SFX.append((T, sfx))
def count(sel, t, to, dur, fmt='en'):
    J.append('(function(){var o={v:0},el=document.querySelector("%s");tl.to(o,{v:%d,duration:%.2f,ease:"power2.out",onUpdate:function(){el.textContent=Math.round(o.v).toLocaleString("%s");}},%.3f);})();' % (sel, to, dur, 'en-IN' if fmt == 'in' else 'en-US', cut(t)))

# intro
i, A = panel(0.4, 6.8, '<div class="eyb">31 DECEMBER</div><div class="big">NEW YEAR<br><span class="gold">2027</span> PLAN</div><div class="ln"></div><div class="sub">GOALS \u2022 SKILLS \u2022 GROWTH</div>')
# goals checklist
i, A = panel(21.5, 41.0, '<div class="eyb">2027 GOALS</div><div class="row" id="ga">\u25a2 GHAR</div><div class="row" id="gb">\u25a2 GAADI</div><div class="row hi" id="gc">\u2705 CONTENT CREATION</div>')
pop('#ga', 24.5); pop('#gb', 26.0); pop('#gc', 33.3, 'cash')
# 2-3 saal
i, A = panel(42.0, 55.0, '<div class="eyb">AGLE 2-3 SAAL</div><div class="row" id="ra">CONFIDENCE <b class="up">\u2197</b></div><div class="row" id="rb">PAISA <b class="up">\u2197</b></div><div class="row" id="rc">NAAM & FAME <b class="up">\u2197</b></div>')
pop('#ra', 46.0); pop('#rb', 47.6, 'cash'); pop('#rc', 49.4)
# 365 days
i, A = panel(70.5, 84.0, '<div class="eyb">2027 CHALLENGE</div><div class="huge"><span id="n365">0</span></div><div class="sub">DIN = 365 VIDEOS</div><div class="ln"></div><div class="row hi" id="pf">\u2705 PORTFOLIO READY</div>')
count('#n365', 72.5, 365, 2.6); pop('#pf', 79.5)
# visible = valuable
panel(91.0, 98.0, '<div class="big">VISIBLE<br><span class="gold">=</span> VALUABLE</div>')
# content ideas
i, A = panel(104.5, 126.0, '<div class="eyb">KYA SIKHAAOGE?</div><div class="chips"><span id="i1">GYM</span><span id="i2">DAILY VLOG</span><span id="i3">HINDI</span><span id="i4">ENGLISH</span><span id="i5">MATHS</span><span id="i6">FINANCE</span></div><div class="sub" id="i7">RECORD \u2192 UPLOAD</div>')
for n, t in enumerate([105.5, 108.5, 113.5, 115.6, 117.0, 119.4, 122.0], 1):
    pop('#i%d' % n, t)
# income 1 lakh
i, A = panel(128.0, 140.0, '<div class="eyb">365 DIN \u00d7 1 REEL</div><div class="money">\u20b9<span id="m1">0</span></div><div class="sub">PER MONTH INCOME POSSIBLE</div>', 'gold-b')
count('#m1', 134.0, 100000, 1.6, 'in'); SFX.append((cut(134.0), 'cash'))
# growth list
i, A = panel(140.0, 147.5, '<div class="row" id="s1">COMMUNICATION <b class="up">\u2197</b></div><div class="row" id="s2">CONFIDENCE <b class="up">\u2197</b></div><div class="row" id="s3">PERSONALITY <b class="up">\u2197</b></div><div class="row" id="s4">NETWORK <b class="up">\u2197</b></div>')
for n, t in enumerate([140.3, 141.6, 142.8, 144.5], 1):
    pop('#s%d' % n, t)
# followers + product
i, A = panel(154.0, 168.0, '<div class="eyb">EXAMPLE</div><div class="row" id="e1">10,000 FOLLOWERS</div><div class="row" id="e2">+ 1 PRODUCT</div><div class="row" id="e3">\u2192 5,000 SALES</div><div class="ln"></div><div class="row hi" id="e4">SKILL + SYSTEM</div>')
pop('#e1', 155.0); pop('#e2', 157.5); pop('#e3', 159.0, 'cash'); pop('#e4', 162.5)
# 500 followers -> 1 lakh
i, A = panel(170.5, 182.0, '<div class="eyb">SIRF 500 FOLLOWERS</div><div class="money">\u20b9<span id="m2">0</span></div><div class="sub">PER MONTH</div>', 'gold-b')
count('#m2', 175.5, 100000, 1.6, 'in'); SFX.append((cut(175.5), 'cash'))
# sell online
i, A = panel(184.5, 196.0, '<div class="eyb">ONLINE SELL KARO</div><div class="chips"><span id="o1">SERVICES</span><span id="o2">eBOOK</span><span id="o3">WEBINAR</span><span id="o4">LIVE WORKSHOP</span></div>')
for n, t in enumerate([189.0, 190.5, 191.6, 192.8], 1):
    pop('#o%d' % n, t)
# AI
i, A = panel(200.0, 216.5, '<div class="eyb">2027 SKILL</div><div class="big">AI + <span class="gold">AUTOMATION</span></div><div class="ln"></div><div class="row" id="a1">5-6 GHANTE KA KAAM</div><div class="row hi" id="a2">\u26a1 KUCH MINUTES MEIN</div>')
pop('#a1', 210.0); pop('#a2', 212.0)
# 7 days workshop
i, A = panel(217.5, 231.0, '<div class="eyb">DEV SHEKHAWAT</div><div class="big">7 DAYS<br><span class="gold">WORKSHOP</span></div><div class="ln"></div><div class="row" id="w1">\u2705 <span id="nb">0</span> BATCHES COMPLETE</div><div class="row" id="w2">\U0001f465 HAZAARON MEMBERS</div>', 'gold-b', 'rise')
pop('#w1', 220.0); count('#nb', 220.0, 23, 1.2); pop('#w2', 225.0)
# followers counter
i, A = panel(231.0, 245.0, '<div class="eyb">STUDENTS KE FOLLOWERS</div><div class="huge"><span id="fk">0</span>K+</div><div class="sub">POWER OF SOCIAL MEDIA</div>')
J.append('tl.set("#fk",{textContent:"10"},%.3f);tl.set("#fk",{textContent:"20"},%.3f);tl.set("#fk",{textContent:"30"},%.3f);tl.set("#fk",{textContent:"40"},%.3f);' % (cut(233.0), cut(234.6), cut(236.0), cut(237.4)))
for t in (233.0, 234.6, 236.0, 237.4):
    SFX.append((cut(t), 'pop'))
# golden chance
panel(259.5, 266.0, '<div class="eyb">DELAY MAT KARO</div><div class="big">5 SAAL KA<br><span class="gold">GOLDEN CHANCE</span></div>')
# workshop syllabus
i, A = panel(269.5, 287.0, '<div class="eyb">7 DAYS WORKSHOP</div><div class="row" id="y1">\U0001f3a5 CONTENT CREATION</div><div class="row" id="y2">\U0001f916 AI TOOLS</div><div class="row" id="y3">\U0001f4f1 PLATFORM GROWTH</div><div class="row hi" id="y4">\U0001f4b0 INCOME</div>', 'gold-b', 'rise')
pop('#y1', 271.5); pop('#y2', 273.3); pop('#y3', 274.5); pop('#y4', 275.8, 'cash')
# rules
i, A = panel(293.5, 301.5, '<div class="row" id="u1">\u2705 ACHHE LOG FOLLOW KARO</div><div class="row" id="u2">\u2705 ACHHI CIRCLE</div><div class="row" id="u3">\u274c NEGATIVITY</div>')
pop('#u1', 294.0); pop('#u2', 296.0); pop('#u3', 298.5)
# Jaipur event
i, A = panel(311.5, 330.0, '<div class="eyb">2026 \u2022 JAIPUR</div><div class="big">LIVE <span class="gold">EVENT</span></div><div class="ln"></div><div class="row" id="j1">100 LOG \u2022 2 DIN</div><div class="row hi" id="j2">2027: AAP BHI INVITED</div>')
pop('#j1', 322.5); pop('#j2', 325.5)
# CTA workshop
i, A = panel(339.0, 357.0, '<div class="eyb">PERSONALLY SEEKHO</div><div class="big">7 DAYS LIVE<br><span class="gold">WORKSHOP</span></div><div class="ln"></div><div class="row hi" id="k1">\U0001f4f2 WHATSAPP NUMBER</div><div class="sub" id="k2">DESCRIPTION MEIN \u2193</div>', 'gold-b', 'rise')
pop('#k1', 344.0); pop('#k2', 345.0, None)
# 24 hours
i, A = panel(378.5, 392.0, '<div class="eyb">ROZ SIRF</div><div class="huge">1<span class="unit">GHANTA</span></div><div class="sub">24 GHANTE MEIN SE</div>')
# subscribe
i, A = panel(393.5, 405.0, '<div class="sbtn" id="sb">\u25b6 SUBSCRIBE</div><div class="sub">LIVE CLASS \u2022 TRAINING VIDEOS</div>', 'clear')
J.append('tl.to("#sb",{scale:0.92,duration:0.12,yoyo:true,repeat:1},%.3f);tl.set("#sb",{backgroundColor:"#2a2a2a",textContent:"\u2713 SUBSCRIBED"},%.3f);' % (cut(396.5), cut(396.62)))
SFX.append((cut(396.5), 'pop'))
# proven system
i, A = panel(405.5, 418.6, '<div class="eyb">7 DAYS WORKSHOP</div><div class="big">PROVEN<br><span class="gold">SYSTEM</span></div><div class="ln"></div><div class="row hi" id="z1">\U0001f4f2 WHATSAPP KARO</div>', 'gold-b', 'rise')
pop('#z1', 413.5)
# happy new year end card
A, B = cut(418.7), L
clip('hny', A, B, '<div id="ny"><div class="nyt">HAPPY NEW YEAR</div><div class="nyy">2027</div></div>')
ft('#ny', '{opacity:0,scale:0.9}', '{opacity:1,scale:1,duration:0.6,ease:"power3.out"}', A)
SFX.append((A, 'rise'))

# bottom gradient for caption readability (lower band only, never on the face)
H.insert(0, '<div id="band" class="clip" data-start="0" data-duration="%.3f"></div>' % L)

json.dump(sorted(SFX), open(os.path.join(HERE, 'sfx.json'), 'w'))
fonts = open(os.path.join(HERE, 'assets/fonts/m.css')).read()
css = open(os.path.join(HERE, 'style.css')).read()
html = f'''<!doctype html>
<html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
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
print('length', L, 'captions', len(caps), 'panels', gi[0], 'sfx', len(SFX))
