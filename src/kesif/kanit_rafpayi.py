# -*- coding: utf-8 -*-
"""KRITIK TEST: kategori aramasinda Bayer + rakip ayni listede mi? -> dijital raf payi"""
import sys, json, time, requests
from collections import Counter
from bs4 import BeautifulSoup
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
B = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
     "Accept-Language":"tr-TR,tr;q=0.9"}

def n11_ara(kelime, sayfa=1):
    u = f"https://www.n11.com/arama?q={requests.utils.quote(kelime)}&pg={sayfa}"
    r = requests.get(u, headers=B, timeout=25)
    s = BeautifulSoup(r.text, "html.parser")
    for ld in s.find_all("script", type="application/ld+json"):
        try: d = json.loads(ld.string or "{}")
        except Exception: continue
        if d.get("@type") == "ItemList":
            out = []
            for o in d.get("itemListElement") or []:
                it = o.get("item", o)
                of = it.get("offers") or {}
                if isinstance(of, list): of = of[0] if of else {}
                br = it.get("brand")
                br = br.get("name") if isinstance(br, dict) else br
                out.append({"marka": br or "?", "ad": it.get("name"),
                            "fiyat": of.get("price"), "url": it.get("url") or o.get("url")})
            return d.get("numberOfItems"), out
    return None, []

BAYER = {"bepanthol","redoxon","supradyn","canesten","aspirin","priorin","elevit","berocca","rennie","aleve","iberogast","bepanthen"}
KATEGORILER = ["pişik kremi", "c vitamini", "multivitamin", "yara kremi", "nemlendirici krem"]

for kat in KATEGORILER:
    toplam, urunler = n11_ara(kat)
    if not urunler:
        print(f"\n### {kat:20s} -> VERI YOK"); continue
    markalar = Counter(u["marka"] for u in urunler)
    bayer_adet = sum(n for m, n in markalar.items() if m and m.lower() in BAYER)
    pay = 100 * bayer_adet / len(urunler)
    print(f"\n### '{kat}' | toplam {toplam} urun | ilk sayfa {len(urunler)} urun")
    print(f"    BAYER DIJITAL RAF PAYI: {bayer_adet}/{len(urunler)} = %{pay:.0f}")
    print(f"    ilk sayfa marka dagilimi: {dict(markalar.most_common(7))}")
    fiy = [u for u in urunler if u["marka"] and u["marka"].lower() in BAYER]
    for u in fiy[:2]:
        print(f"      >> BAYER: {u['ad'][:50]} | {u['fiyat']} TL")
    time.sleep(1.5)
