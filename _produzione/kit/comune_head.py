"""Testa comune dei video ParrhesIA (ricostruita il 23/12/2026; copia in sito/_produzione/kit/comune_head.py).
In head.py: exec(open("/home/claude/comune_head.py").read()), poi m.SCENES = [S(...), ...], funzioni sc_* e m.SC.update({...}).
"""
import os, sys
D = os.path.dirname(os.path.abspath(sys.argv[0]))
sys.path.insert(0, D)
import make as m
from make import *
from PIL import Image, ImageDraw
m.START = 0.3
BLUE = (66, 133, 244); GREEN = (52, 168, 83); GOLD = (232, 182, 50)

def S(sub, spk=None, name="scena"):
    """Una scena: sottotitolo, testo parlato (stesso numero di parole), nome della scena."""
    return (sub, spk if spk else sub, name)

def _st(seg):
    return 0.0 if abs(seg["t0"] - m.START) < 1e-6 else seg["t0"] - m.GAP / 2

def wstart(seg, word):
    """Tempo locale (come lt) in cui si pronuncia la prima parola del sottotitolo che contiene `word`."""
    toks = seg["sub"].split()
    for i, w in enumerate(toks):
        if word in w:
            return seg["words"][i][0] - _st(seg)
    return 0.0

def ap(lt, t, d=0.4):
    return ease((lt - t) / d)

def fade(col, a):
    a = max(0.0, min(1.0, a))
    return tuple(int(lerp(BG[i], col[i], a)) for i in range(3))

def titolo(d, n, t, lt, size=110):
    a = ease(lt / 0.5)
    d.text((80, 300), str(n), font=F(BLACK, int(lerp(180, 260, a))), fill=RED, anchor="lm")
    d.text((240, 300), t, font=F(BLACK, size), fill=fade(INK, a * 1.5), anchor="lm")

def card(d, lt, seg, key, y, h, col, head, sub_list, hsize=70, ssize=36):
    t = wstart(seg, key)
    if lt < t - 0.15: return
    a = ap(lt, t - 0.15)
    x0 = lerp(140, 90, a); x1 = W - x0
    d.rounded_rectangle([x0, y, x1, y + h], radius=18, fill=(24, 24, 24), outline=fade(col, a), width=4)
    cy = y + 22 + hsize * 0.55
    d.text((W / 2, cy), head, font=F(BLACK, hsize), fill=fade(col, a), anchor="mm")
    yy = cy + hsize * 0.55 + 14
    for s in sub_list:
        d.text((W / 2, yy), s, font=F(INTER_SB, ssize), fill=fade(INK, a), anchor="ma"); yy += ssize * 1.3

def domanda(im, d, lt, rows):
    a = ease(lt / 0.5)
    d.rectangle([0, 0, W, H], fill=tuple(int(lerp(BG[i], (120, 20, 20)[i], a)) for i in range(3)))
    d.text((W / 2, 560), "LA DOMANDA DI PARRHESIA", font=F(XB, 64), fill=fade((240, 200, 190), a), anchor="mm")
    y = 700
    for i, r in enumerate(rows):
        aa = ease((lt - 0.3 - i * 0.25) / 0.4)
        d.text((W / 2, y), r, font=F(BLACK, 112), fill=tuple(int(lerp(120, 240, aa)) for _ in range(3)) if aa > 0 else (120, 20, 20), anchor="mm")
        y += 118
