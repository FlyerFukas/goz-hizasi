# -*- coding: utf-8 -*-
"""Hangi Turkiye e-ticaret kanallari duz HTTP ile erisilebilir? Bepanthol testi."""
import sys, requests
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

BASLIK = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
          "Accept-Language": "tr-TR,tr;q=0.9",
          "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"}

KANALLAR = [
    ("Gratis",        "https://www.gratis.com/arama?q=bepanthol"),
    ("Watsons",       "https://www.watsons.com.tr/search?text=bepanthol"),
    ("Rossmann",      "https://www.rossmann.com.tr/arama?q=bepanthol"),
    ("Dermoeczanem",  "https://www.dermoeczanem.com/arama?q=bepanthol"),
    ("Vitaminler",    "https://www.vitaminler.com/arama?q=redoxon"),
    ("Hepsiburada",   "https://www.hepsiburada.com/ara?q=bepanthol"),
    ("N11",           "https://www.n11.com/arama?q=bepanthol"),
    ("Migros",        "https://www.migros.com.tr/arama?q=bepanthol"),
    ("EczaneRehberi", "https://www.eczanem.com/arama?q=bepanthol"),
]

for ad, url in KANALLAR:
    try:
        r = requests.get(url, headers=BASLIK, timeout=20, allow_redirects=True)
        g = r.text.lower()
        korumali = "just a moment" in g or "cf-browser-verification" in g or "captcha" in g
        gecti = "bepanthol" in g or "redoxon" in g
        fiyat_izi = ("tl" in g and ("₺" in r.text or "fiyat" in g))
        durum = "KORUMALI" if korumali else ("VERI VAR" if gecti else "urun yok/JS")
        print(f"{ad:14s} | HTTP {r.status_code} | {len(r.text):>8,} kr | {durum:9s} | fiyat izi: {fiyat_izi}")
    except Exception as e:
        print(f"{ad:14s} | HATA: {type(e).__name__}: {str(e)[:60]}")
