# -*- coding: utf-8 -*-
"""N11 server-side render mi? Gercek fiyat cikiyor mu?"""
import sys, re, json, requests
from bs4 import BeautifulSoup
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
BASLIK = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
          "Accept-Language": "tr-TR,tr;q=0.9"}

for kelime in ["bepanthol", "redoxon"]:
    url = f"https://www.n11.com/arama?q={kelime}"
    r = requests.get(url, headers=BASLIK, timeout=25)
    s = BeautifulSoup(r.text, "html.parser")
    fiyatlar = re.findall(r"(\d{1,3}(?:\.\d{3})*,\d{2})\s*TL", r.text)
    print(f"\n### {kelime} | HTTP {r.status_code} | {len(r.text):,} kr | {len(fiyatlar)} fiyat deseni")

    kartlar = s.select("li.column") or s.select("div.pro") or s.select("[data-id]")
    print(f"    urun karti: {len(kartlar)}")
    for k in kartlar[:5]:
        ad = k.select_one("h3, .productName, .plink")
        fi = k.select_one(".newPrice, .priceContainer, ins")
        ad = ad.get_text(strip=True)[:50] if ad else "?"
        fi = fi.get_text(strip=True)[:18] if fi else "?"
        print(f"      {ad:50s} | {fi}")
    if kelime == "bepanthol":
        open("veri/n11_ham.html","w",encoding="utf-8").write(r.text)
        lds = s.find_all("script", type="application/ld+json")
        print(f"    JSON-LD: {len(lds)} blok")
        for ld in lds[:3]:
            try:
                d = json.loads(ld.string or "{}")
                print(f"      @type={d.get('@type')} keys={list(d.keys())[:6]}")
            except Exception: pass
