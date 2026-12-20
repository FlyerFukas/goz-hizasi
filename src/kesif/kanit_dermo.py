# -*- coding: utf-8 -*-
"""Dermoeczanem yapisini coz: gercek fiyat/urun verisi cikariliyor mu?"""
import sys, re, json, requests
from bs4 import BeautifulSoup
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

BASLIK = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
          "Accept-Language": "tr-TR,tr;q=0.9"}

url = "https://www.dermoeczanem.com/arama?q=bepanthol"
r = requests.get(url, headers=BASLIK, timeout=25)
open("veri/dermo_ham.html", "w", encoding="utf-8").write(r.text)
print(f"HTTP {r.status_code} | {len(r.text):,} karakter -> veri/dermo_ham.html")

s = BeautifulSoup(r.text, "html.parser")

# 1) Yapisal veri (JSON-LD) var mi?
ldler = s.find_all("script", type="application/ld+json")
print(f"\n[1] JSON-LD blok sayisi: {len(ldler)}")
for ld in ldler[:4]:
    try:
        d = json.loads(ld.string or "{}")
        t = d.get("@type")
        print(f"    @type={t}", end="")
        if t == "Product":
            o = d.get("offers", {})
            o = o[0] if isinstance(o, list) and o else o
            print(f" | {str(d.get('name'))[:45]} | {o.get('price')} {o.get('priceCurrency')} | {o.get('availability','')}", end="")
        print()
    except Exception as e:
        print(f"    parse hatasi: {type(e).__name__}")

# 2) Urun kartlarini bul
print("\n[2] Urun karti adaylari:")
for sec in ["div.product-item", "div.showcase", "li.product", "[data-product-id]",
            "div.product-card", "article", ".prd", ".product"]:
    n = len(s.select(sec))
    if n: print(f"    {sec:24s} -> {n} adet")

# 3) Fiyat izleri
fiyatlar = re.findall(r"(\d{1,3}(?:\.\d{3})*,\d{2})\s*(?:TL|₺)", r.text)
print(f"\n[3] Sayfada TL fiyat deseni: {len(fiyatlar)} adet")
print(f"    ornekler: {fiyatlar[:10]}")

# 4) Marka gecisi
for m in ["bepanthol","bepanthen","redoxon","supradyn","canesten","priorin","aspirin","elevit"]:
    c = r.text.lower().count(m)
    if c: print(f"    '{m}' -> {c} kez")
