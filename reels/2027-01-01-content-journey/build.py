"""Overlay for "1jan 2027.mov" (9:00 after cuts, 16:9): reference-style captions at the bottom and a
right-side step panel whose points appear in speaking order. No stickers, no sound effects.
Everything is on the CUT timeline (keep.json). wcut.json = word timestamps of the cut voice track."""
import json, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = json.load(open(os.path.join(HERE, 'keep.json')))
L = round(sum(b - a for a, b in KEEP), 3)
from captions import CAP
exec(open(os.path.join(HERE, 'align_part.py')).read())   # -> phr (caption phrases with times), norm(), WT, wtok

KW = set('''2027 CONTENT CREATION JOURNEY START GAME PLAN PROBLEM BEGINNER GUIDE PAGE PURPOSE GROW BRAND HELP VALUE SAAL FACT NICHE
FITNESS COMEDY SINGING DANCE FINANCE BUSINESS AI CREATORS PEHLA QUALITY BIO PROFILE HIGHLIGHTS CONFIDENCE OPTIMIZE 10-12 LIST
VLOGGING STORYTELLING CAMERA INTRODUCTION OVERTHINKING PHONE MIC 99% GALTI GHAR CITY GAON VISHWAS DARTA JOURNEY STUDIO FOLLOW
IGNORE POWER REALITY JUDGE LAKHON JANUARY CHALLENGE DAILY YOUTUBE INSTAGRAM RIGHT MUHURAT PERFECT SUPPORT NAAM EDUCATION FAMILY
PRACTICE CHATGPT SCRIPT AASAN NUMBER HABIT LIFE FOCUS ENERGY DIL BLOCK ROCKET SEEKHNA GUIDANCE KNOWLEDGE 50 CONFUSE LIVE GROWTH
MENTOR 5 1 SYSTEM WORKSHOP 7 CONSISTENCY BATCH WHATSAPP DESCRIPTION TEAM TARGET INCOME MESSAGE DETAILS'''.split())

H, J = [], []
def ft(s, f, t_, t): J.append('tl.fromTo("%s",%s,%s,%.3f);' % (s, f, t_, t))
def tt(s, t_, t): J.append('tl.to("%s",%s,%.3f);' % (s, t_, t))
def clip(i, a, b, inner): H.append('<div id="%s" class="clip" data-start="%.3f" data-duration="%.3f">%s</div>' % (i, a, max(0.1, b - a), inner))

for k, (s, e, gg) in enumerate(phr):
    up = [w.upper() for w in gg]
    hi = next((i for i, w in enumerate(up) if w.strip('?!,.:') in KW), None)
    html = ' '.join('<b>%s</b>' % w if i == hi else w for i, w in enumerate(up))
    if e - s < 0.3: e = s + 0.5
    clip('cp%d' % k, s, e, '<div class="capw"><span class="cap" id="c%d">%s</span></div>' % (k, html))
    ft('#c%d' % k, '{opacity:0,scale:0.9}', '{opacity:1,scale:1,duration:0.15,ease:"power2.out"}', s)

# caption lines with the start time of their first phrase (already aligned to the voice)
LINES = []; _k = 0
for _a in sorted(CAP):
    for _x in CAP[_a]:
        LINES.append((_x.lower(), phr[_k][0])); _k += len(split_phrases(_x))

def find(kw, after, before=None):
    """start time of the first caption line containing kw, at or after `after` (cut seconds)"""
    kw = kw.lower()
    for txt, t in LINES:
        if t >= after - 1.0 and (before is None or t <= before) and kw in txt:
            return t
    return None

# ---- right-side step panel ----
SECTIONS = [
    # (label, heading, start, end, [(item, keyword, search-from)])
    ('2027', 'CONTENT JOURNEY<br>KAISE START KAREIN?', 0.4, None, [('Start karna = sabse bada game', 'sabse bada game', 3), ('Plan bahut, start nahi', 'start hi nahi', 10), ('Main guide karunga', 'guide', 28)]),
    ('STEP 1', 'PURPOSE CLEAR KARO', ('page', 36), None, [('Apna page banao', 'page', 36), ('Long-term purpose socho', 'long', 44), ('Social media pe grow', 'social', 47),
        ('Strong personal brand', 'personal', 49), ('Logon ko value do', 'value', 59), ('2-3 saal consistency', 'saal', 62)]),
    ('STEP 2', 'APNI NICHE CHUNO', ('fitness', 76), None, [('Fitness', 'fitness', 76), ('Comedy', 'comedy', 77), ('Singing', 'singing', 78), ('Dance', 'dance', 79),
        ('Finance / Business', 'finance', 80), ('AI Content', 'ai content', 82)]),
    ('STEP 2', 'CREATORS KO STUDY KARO', ('creators', 90), None, [('Unka pehla video', 'pehla video', 94), ('Shuruaat & quality', 'quality', 97), ('Bio & profile', 'bio', 100),
        ('Highlights', 'highlight', 104), ('10-12 creators ki list', 'list', 122), ('Storytelling samjho', 'storytelling', 136)]),
    ('RESULT', 'CONFIDENCE BADHEGA', ('confidence', 142), None, [('Confidence automatic \u2197', 'confidence', 142), ('Start kaise karna hai', 'start kaise', 150),
        ('Camera pe kya bolna hai', 'camera ke', 152)]),
    ('STEP 3', 'PEHLA VIDEO:<br>INTRODUCTION', ('introduction', 166), None, [('Overthinking mat karo', 'overthinking', 168), ('Jo phone hai, usi se', 'phone', 170),
        ('Jahan ho, wahin se start', 'wahin', 174), ('Galti: setup ka wait', 'galti', 185)]),
    ('MINDSET', 'APNI JOURNEY DIKHAO', ('vishwas', 208), None, [('Khud pe vishwas', 'vishwas', 208), ('Darna nahi', 'darta', 212), ('Aaj ki haalat dikhao', 'haalat', 214),
        ('Log journey follow karenge', 'follow karenge', 220)]),
    ('MINDSET', 'LOGON KO IGNORE KARO', ('parivaar', 238), None, [('Parivaar, ghar wale', 'parivaar', 238), ('Log judge karenge', 'judge', 248), ('Bolna logon ka kaam', 'bolna logon', 257)]),
    ('1 JAN 2027', 'AAJ SE CHALLENGE LO', ('challenge', 271), None, [('Daily video, har platform', 'daily saare', 272), ('Right time kabhi nahi aata', 'right time', 279),
        ('Muhurat ka wait mat karo', 'muhurat', 282), ('Perfect time = AAJ', 'perfect', 302)]),
    ('FIRST VIDEO', 'APNA INTRODUCTION', ('introduction', 313), None, [('Naam', 'naam', 314), ('Gaon / City', 'gaon', 315), ('Education', 'education', 317), ('Family', 'family', 318),
        ('Daily vlog ka promise', 'daily video', 319)]),
    ('TIP', 'CHATGPT USE KARO', ('chatgpt', 329), None, [('Play Store se download', 'download', 331), ('Script likhwao', 'script', 337)]),
    ('HABIT', 'ROZ VIDEO BANAO', ('pehla video karo', 359), None, [('Pehla, doosra, teesra...', 'pehla video karo', 359), ('Automatic habit', 'habit', 362), ('Vishwas rakho', 'vishwas rakho', 365),
        ('Dil se karo', 'dil se', 380), ('Negativity? Block karo', 'block', 391)]),
    ('SEEKHNA ZAROORI', 'BINA SEEKHE<br>GROWTH NAHI', ('rocket', 394), None, [('YouTube pe confusion', 'youtube pe aaj', 402), ('Live classes mein seekho', 'live classes', 425),
        ('Mentor: 5 saal \u2192 1 saal', 'mentor ho', 440)]),
    ('MENTOR DETA HAI', 'GUIDANCE \u2022 SYSTEM \u2022 SUPPORT', ('guidance, system', 448), None, [('Guidance', 'guidance', 448), ('System', 'system', 448), ('Support', 'support', 448)]),
    ('NEW BATCH', '7 DAYS LIVE<br>WORKSHOP', ('workshop karta', 455), None, [('Live, practical sikhana', 'practical', 468), ('Consistency = growth', 'consistency', 481),
        ('New batch aa raha hai', 'new batch', 485), ('WhatsApp number description mein \u2193', 'description mein number', 492)]),
    ('COMMENT KARO', '2027 KE TARGET', ('achieve', 510), None, [('Kya achieve karna hai', 'achieve', 510), ('Kitni income karni hai', 'income karni', 512), ('Likhoge to poore honge', 'target likhoge', 515)]),
    ('ABHI MESSAGE KARO', 'WORKSHOP JOIN KARO', ('workshop join', 525), L, [('Content creation seekho', 'content creation seekhna', 525), ('Details WhatsApp pe', 'details', 532)]),
]
starts = []
for sec in SECTIONS:
    st = sec[2]
    if isinstance(st, tuple):
        t = find(st[0], st[1]); st = (t - 0.3) if t is not None else st[1]
    starts.append(st)
log = []
for n, (label, head, _, end, items) in enumerate(SECTIONS):
    a = starts[n]; b = end if end is not None else (starts[n + 1] - 0.2 if n + 1 < len(SECTIONS) else L)
    b = min(b, a + 56)   # never keep a panel up for more than 56 s
    rows = ''
    times = []
    for i, (txt, kw, frm) in enumerate(items):
        t = find(kw, max(frm, a), b)
        if t is None or t < a: t = a + 0.6 + i * 0.9
        times.append(max(t, a + 0.35 + 0.15 * i))
        rows += '<div class="it" id="s%d_%d"><span class="num">%02d</span><span class="tx">%s</span></div>' % (n, i, i + 1, txt)
    clip('sp%d' % n, a, b, '<div class="side" id="sd%d"><div class="lab">%s</div><div class="hd">%s</div><div class="items">%s</div></div>' % (n, label, head, rows))
    ft('#sd%d' % n, '{opacity:0,x:50}', '{opacity:1,x:0,duration:0.5,ease:"power3.out"}', a)
    for i, t in enumerate(times):
        ft('#s%d_%d' % (n, i), '{opacity:0,x:30}', '{opacity:1,x:0,duration:0.4,ease:"power3.out"}', t)
    tt('#sd%d' % n, '{opacity:0,x:40,duration:0.35,ease:"power2.in"}', b - 0.37)
    log.append('%6.1f-%6.1f %-18s %s' % (a, b, label, ' '.join('%.1f' % t for t in times)))
open(os.path.join(HERE, 'sections_timing.txt'), 'w').write('\n'.join(log))

fonts = open(os.path.join(HERE, 'assets/fonts/m.css')).read()
css = open(os.path.join(HERE, 'style.css')).read()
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
print('length', L, 'phrases', len(phr), 'sections', len(SECTIONS))
