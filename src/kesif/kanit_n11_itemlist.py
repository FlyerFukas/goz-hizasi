# -*- coding: utf-8 -*-
import sys, json, re
from bs4 import BeautifulSoup
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
html = open("veri/n11_ham.html", encoding="utf-8").read()
s = BeautifulSoup(html, "html.parser")
for ld in s.find_all("script", type="application/ld+json"):
    try: d = json.loads(ld.string or "{}")
    except Exception: continue
    if d.get("@type") != "ItemList": continue
    print(f"ItemList: {d.get('numberOfItems')} urun | {d.get('name')}")
    ogeler = d.get("itemListElement") or []
    print(f"itemListElement: {len(ogeler)} kayit\n")
    for o in ogeler[:8]:
        it = o.get("item", o)
        offers = it.get("offers") or {}
        if isinstance(offers, list): offers = offers[0] if offers else {}
        rating = it.get("aggregateRating") or {}
        print(f"  {str(it.get('name'))[:58]:58s} | {offers.get('price')} {offers.get('priceCurrency','')} "
              f"| marka={(it.get('brand') or {}).get('name') if isinstance(it.get('brand'),dict) else it.get('brand')} "
              f"| puan={rating.get('ratingValue')} ({rating.get('reviewCount') or rating.get('ratingCount')})")
    if not ogeler:
        print("  itemListElement bos -> anahtarlar:", list(d.keys()))
# fallback: sayfadaki urun linki + fiyat ciftleri
print("\n--- HTML fallback: urun adi + fiyat ---")
for a in s.select("a[href*='/urun/']")[:1]: pass
kartlar = s.select("div.columnContent, li[data-id], div.pro")
print(f"kart adayi: {len(kartlar)}")
adlar = [x.get("title") or x.get_text(strip=True)[:50] for x in s.select("a.plink, h3.productName")][:8]
print("adlar:", adlar)
