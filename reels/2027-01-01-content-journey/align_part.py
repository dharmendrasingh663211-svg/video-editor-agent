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
for k in range(len(phr)):  # monotonic, readable, no gaps < 0.6 s
    if k and phr[k][0] < phr[k - 1][0]: phr[k][0] = phr[k - 1][0]
    phr[k][1] = max(phr[k][1], phr[k][0] + 0.45)
for k in range(len(phr) - 1):
    if phr[k + 1][0] - phr[k][1] < 1.2: phr[k][1] = phr[k + 1][0]
    phr[k][1] = min(phr[k][1], phr[k + 1][0]) if phr[k + 1][0] > phr[k][0] else phr[k][1]
print('caption words matched: %d of %d' % (len(match), n))
