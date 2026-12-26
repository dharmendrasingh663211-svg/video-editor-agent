"""Builds index.html for the "24 dec skill" reel.

Run:  python3 build.py   (from this folder), then render with HyperFrames (see README).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
L = 99.78

# Bottom captions, start to end: one line, one size, plain white.
SEG = [
    # kid's clip (0 - 49.85)
    (0.0, 1.3, "kya is chhote bacche ne"), (1.3, 2.0, "sahi kaha guys?"),
    (2.0, 3.8, "aaj bhi saare bacchon ko"), (3.8, 5.6, "India mein yahi padhaya ja raha"),
    (5.6, 7.5, "ki kis raja ne kaun se rajya"), (7.5, 9.0, "par hamla kiya, kyun kiya tha"),
    (9.0, 11.6, "lekin jab college khatam hoga na"), (11.6, 14.5, "to ye sab nahi poochhenge"),
    (14.5, 16.3, "poochhenge coding aati hai?"), (16.3, 17.9, "Data Science aata hai?"),
    (17.9, 19.5, "AI ke baare mein pata hai?"), (19.5, 21.2, "jab ye saari duniya"),
    (21.2, 23.6, "tez technology pe chal rahi hai"), (23.6, 25.6, "jaise Gemini AI, ChatGPT"),
    (25.6, 28.6, "to hum history mein kyun atke hain?"), (28.6, 31.4, "main maanta hoon"),
    (31.4, 33.6, "chalo, history jaanna zaroori hai"), (33.6, 37.3, "lekin 300-500 saal purani"),
    (37.3, 38.4, "baat jo beet chuki hai"), (38.4, 41.2, "wo jaan ke hum kya karenge?"),
    (41.2, 44.0, "usse hamara future nahi banega"), (44.0, 46.3, "isliye padhane ka tareeka badlo"),
    (46.3, 48.6, "jo students ko zaroorat hai na"), (48.6, 49.85, "wo padhao"),
    # Dev's part
    (49.85, 50.95, "Is bacche ki baat se"), (50.95, 51.6, "main agree karta hoon"),
    (51.6, 52.6, "ye bilkul sahi bol raha hai"), (52.6, 54.5, "agar aaj bhi 20-30 saal purani"),
    (54.5, 55.6, "cheezein rat rahe ho"), (55.6, 57.0, "to tumhara future khatre mein hai"),
    (57.0, 58.5, "tumhe market ki high paying"), (58.5, 59.9, "skills seekhni hain"),
    (59.9, 60.9, "jisse tum grow kar pao"), (60.9, 61.9, "tumhe AI seekhna chahiye"),
    (61.9, 63.0, "Sales seekhni chahiye"), (63.0, 64.3, "Marketing seekhni chahiye"),
    (64.3, 65.9, "Content creation start karo"), (65.9, 67.6, "agar aaj seekhna start karoge"),
    (67.6, 70.0, "to 2-3 saal mein grow kar sakte ho"), (70.0, 72.0, "to mere bhai, high paying skills"),
    (72.0, 73.8, "seekho jisse future bane"), (73.8, 75.3, "agar tum degree kar rahe ho"),
    (75.3, 77.4, "lekin nahi pata kaun si skill"), (77.4, 78.6, "kaise seekhein, kya kaam aayega"),
    (78.6, 80.1, "main tumhe guide kar sakta hoon"), (80.1, 82.3, "7 Days Live Workshop la raha hoon"),
    (82.3, 84.6, "jahan 25 skills ke baare mein"), (84.6, 85.9, "bataunga, saath mein ye bhi"),
    (85.9, 87.9, "phone se content bana ke"), (87.9, 89.6, "social media pe kaise grow karo"),
    (89.6, 90.9, "ye sab bilkul live"), (90.9, 92.5, "serious ho? seekhna chahte ho?"),
    (92.5, 93.5, "page follow karo"), (93.5, 94.75, "comment karo \u201cYES\u201d"),
    (94.75, 95.9, "reel save karo"), (95.9, 96.9, "mujhe personally send karo"),
    (96.9, 98.3, "follow zaroor kar lena"), (98.3, L, "saath mein grow karenge"),
]

H, J = [], []
def ft(s, f, t_, t): J.append('tl.fromTo("%s",%s,%s,%.3f);' % (s, f, t_, t))
def tt(s, t_, t): J.append('tl.to("%s",%s,%.3f);' % (s, t_, t))
def clip(i, a, b, inner):
    H.append('<div id="%s" class="clip" data-start="%.3f" data-duration="%.3f">%s</div>' % (i, a, b - a, inner))

for k, (s, e, txt) in enumerate(SEG):
    clip('cp%d' % k, s, e, '<div class="cap" id="c%d">%s</div>' % (k, txt))
    ft('#c%d' % k, '{opacity:0,y:8}', '{opacity:1,y:0,duration:0.18,ease:"power2.out"}', s)

# Top hook: whole video.
clip('hookw', 0.0, L, '<div id="hook"><div class="k1">😳 ये छोटा सा बच्चा भी Degree और Skills<br>का फर्क समझ गया... तो आप कब समझोगे?</div>'
     '<div class="kl"></div><div class="k2">🚨 ये 30 सेकंड आपकी सोच बदल सकते हैं, वीडियो Skip मत करना! 🔥</div></div>')
ft('#hook .k1', '{opacity:0,y:14}', '{opacity:1,y:0,duration:0.5,ease:"power3.out"}', 0.05)
ft('#hook .kl', '{scaleX:0}', '{scaleX:1,duration:0.5,ease:"power2.out"}', 0.35)
ft('#hook .k2', '{opacity:0,y:10}', '{opacity:1,y:0,duration:0.45,ease:"power3.out"}', 0.5)

# Skills growth graph (57 - 70), under the face.
pts = [(61.0, 'AI', 250, 175), (62.1, 'SALES', 430, 135), (63.4, 'MARKETING', 620, 92), (64.6, 'CONTENT', 810, 52)]
dots = ''.join('<g class="pt" id="p%d"><circle cx="%d" cy="%d" r="11" class="dot"/><circle cx="%d" cy="%d" r="22" class="ring"/>'
               '<text x="%d" y="%d" class="lb">%s</text></g>' % (n, x, y, x, y, x, y - 26, lab) for n, (t, lab, x, y) in enumerate(pts))
svg = ('<svg width="960" height="250" viewBox="0 0 960 250"><defs><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1">'
       '<stop offset="0" stop-color="#fff" stop-opacity="0.22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
       '<g class="grid"><line x1="40" y1="60" x2="920" y2="60"/><line x1="40" y1="120" x2="920" y2="120"/><line x1="40" y1="180" x2="920" y2="180"/><line x1="40" y1="232" x2="920" y2="232"/></g>'
       '<path id="area" d="M40 228 C150 226 180 200 250 175 S360 145 430 135 S560 100 620 92 S740 65 810 52 L900 30 L900 232 L40 232 Z" fill="url(#fa)"/>'
       '<path id="ln" d="M40 228 C150 226 180 200 250 175 S360 145 430 135 S560 100 620 92 S740 65 810 52 L900 30" class="ln" pathLength="1"/>' + dots + '</svg>')
clip('grw', 57.0, 70.0, '<div id="gr" class="panel"><div class="gt"><span>MARKET KI HIGH PAYING SKILLS</span><span class="gd">DEMAND \u2197</span></div>%s</div>' % svg)
ft('#gr', '{opacity:0,y:16}', '{opacity:1,y:0,duration:0.5,ease:"power3.out"}', 57.0)
ft('#ln', '{strokeDashoffset:1}', '{strokeDashoffset:0,duration:3.2,ease:"power2.inOut"}', 57.3)
ft('#area', '{opacity:0}', '{opacity:1,duration:1.2}', 58.6)
for n, (t, lab, x, y) in enumerate(pts):
    ft('#p%d' % n, '{opacity:0,scale:0.4,svgOrigin:"%d %d"}' % (x, y), '{opacity:1,scale:1,duration:0.4,ease:"back.out(2.5)"}', t)
    ft('#p%d .ring' % n, '{opacity:0.8,scale:0.5,svgOrigin:"%d %d"}' % (x, y), '{opacity:0,scale:1.6,duration:0.9,ease:"power2.out"}', t)
tt('#gr', '{opacity:0,duration:0.3}', 69.7)

# Workshop card (80.1 - 90.9), under the face.
clip('wsw', 80.1, 90.9, '<div id="ws" class="panel"><div class="w1">7 DAYS LIVE WORKSHOP</div><div class="wl"></div>'
     '<div class="w2"><span id="w25">25</span> HIGH PAYING SKILLS &nbsp;\u2022&nbsp; CONTENT &nbsp;\u2022&nbsp; GROWTH</div></div>')
ft('#ws', '{opacity:0,y:16}', '{opacity:1,y:0,duration:0.5,ease:"power3.out"}', 80.1)
ft('#w25', '{scale:1}', '{scale:1.35,duration:0.25,yoyo:true,repeat:1,ease:"sine.inOut"}', 83.1)
tt('#ws', '{opacity:0,duration:0.3}', 90.6)

# CTA (92.3 - end), under the face.
clip('ctaw', 92.3, L, '<div id="cta"><div class="cb" id="b1">FOLLOW</div><div class="cb main" id="b2">COMMENT \u201cYES\u201d</div>'
     '<div class="cb" id="b3">SAVE</div><div class="cb" id="b4">SEND</div></div>')
for n, t in [(1, 92.6), (2, 93.6), (3, 94.9), (4, 96.2)]:
    ft('#b%d' % n, '{opacity:0,y:12}', '{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}', t)

fonts = open(os.path.join(HERE, 'assets/fonts/m.css')).read()
css = open(os.path.join(HERE, 'style.css')).read()
html = f'''<!doctype html>
<html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{fonts}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{L}" data-width="1080" data-height="1920">
<video id="vid" class="clip" src="assets/main.mp4" data-start="0" data-duration="{L}" muted playsinline></video>
{chr(10).join(H)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script></body></html>'''
open(os.path.join(HERE, 'index.html'), 'w').write(html)
print('captions', len(SEG))
