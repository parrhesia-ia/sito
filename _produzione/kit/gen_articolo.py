"""Bozza articolo + foto + post Facebook per ParrhesIA (ricostruito il 23/12/2026; copia in sito/_produzione/kit/gen_articolo.py).
foto(slug, src, ox, oy, cap, artist, page, lic, licurl): ridimensiona a 1280 px, ritaglia al massimo 1280x720 e registra in data/foto.json.
genera(art, formato, card_somm, data_iso, fb_path, tags): scrive _bozze/<slug>.html, la scheda _bozze/<slug>.json e il post Facebook.
"""
import os, sys, json, re, html
from PIL import Image
R = "/home/claude/sito"
sys.path.insert(0, f"{R}/tools")
import nuovo_articolo as na

def foto(slug, src, ox, oy, cap, artist, page, lic, licurl):
    im = Image.open(src).convert("RGB")
    s = 1280 / im.width; im = im.resize((1280, int(im.height * s)), Image.LANCZOS)
    if im.height > 720:
        top = max(0, min(im.height - 720, (im.height - 720) // 2 + int(oy)))
        im = im.crop((0, top, 1280, top + 720))
    out = f"{R}/assets/foto/{slug}.jpg"; im.save(out, quality=86)
    p = f"{R}/data/foto.json"; d = json.load(open(p, encoding="utf-8"))
    d[slug] = {"file": f"assets/foto/{slug}.jpg", "w": im.width, "h": im.height, "cap": cap, "artist": artist,
               "page": page, "lic": lic, "licurl": licurl}
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return out

def _testo(h):
    h = re.sub(r"</b><span>", " · ", h); h = re.sub(r'<div class="stat">', "• ", h)
    h = re.sub(r"<li>", "• ", h); h = re.sub(r"</(p|li|h2|div)>", "\n", h)
    h = re.sub(r'<span class="num">(\d+)</span>', r"\1. ", h)
    h = re.sub(r"<[^>]+>", "", h); h = html.unescape(h)
    return re.sub(r"\n\s*\n+", "\n\n", "\n".join(l.strip() for l in h.split("\n"))).strip()

def genera(art, formato, card_somm, data_iso, fb_path, tags):
    os.makedirs(f"{R}/_bozze", exist_ok=True)
    na.BASE = f"{R}/_bozze"
    path = na.scrivi(art)
    side = {"titolo": art["titolo"], "formato": formato, "sommario": card_somm, "data": data_iso, "data_testo": art["data_testo"],
            "url": "", "bozza": art["slug"]}
    fj = json.load(open(f"{R}/data/foto.json", encoding="utf-8"))
    if art["slug"] in fj: side["img"] = fj[art["slug"]]["file"]
    json.dump(side, open(f"{R}/_bozze/{art['slug']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    corpo = _testo(art["corpo_html"])
    fonti = "\n".join(f"• {t}: {u}" for t, u in art["fonti"])
    fb = (f"{art['titolo'].upper()}\n\n{art['sommario']}\n\n{corpo}\n\nFONTI\n{fonti}\n\n"
          f"Articolo completo su parrhesia-ia.com/articoli/{art['slug']}.html\n\n"
          f"Contenuto generato con IA e verificato sulle fonti.\n\n{tags}\n")
    os.makedirs(os.path.dirname(os.path.abspath(fb_path)), exist_ok=True)
    open(fb_path, "w", encoding="utf-8").write(fb)
    print(path)
    return path
