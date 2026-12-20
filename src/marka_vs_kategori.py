# -*- coding: utf-8 -*-
"""BASLIK BULGU TESTI: marka adiyla arayinca var, kategori adiyla arayinca yok mu?

Trade marketing dilinde: brand search'te bulunurluk var ama category search'te yok.
Sonuc: markayi zaten bilen bulur, bilmeyen bulamaz -> yeni shopper kazanimi sifir.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
import kanal_trendyol, kanal_n11
from markalar import bayer_mi

TESTLER = [
    ("Priorin",   "priorin",   ["saç dökülmesi vitamini", "biotin"]),
    ("Redoxon",   "redoxon",   ["c vitamini"]),
    ("Supradyn",  "supradyn",  ["multivitamin"]),
    ("Bepanthol", "bepanthol", ["nemlendirici krem"]),
]

def bayer_say(kayit, marka):
    u = [x for x in kayit.get("urunler", []) if not x.get("sponsorlu")]
    return sum(1 for x in u if (bayer_mi(x["marka"], x["ad"]) or "") == marka), len(u)

sonuc = []
for marka, marka_kelime, kategori_kelimeleri in TESTLER:
    r = kanal_trendyol.ara(marka_kelime)
    mb, mt = bayer_say(r, marka)
    print(f"\n### {marka}")
    print(f"  MARKA ARAMASI  '{marka_kelime}': organik {mt} sonuç, {mb} tanesi {marka}")
    kayit = {"marka": marka, "marka_arama": marka_kelime,
             "marka_bulunan": mb, "marka_toplam": mt, "kategoriler": []}
    for kk in kategori_kelimeleri:
        rk = kanal_trendyol.ara(kk)
        kb, kt = bayer_say(rk, marka)
        print(f"  KATEGORI ARAMA '{kk}': organik {kt} sonuç, {kb} tanesi {marka}")
        kayit["kategoriler"].append({"arama": kk, "bulunan": kb, "toplam": kt})
    sonuc.append(kayit)

os.makedirs("cikti", exist_ok=True)
json.dump(sonuc, open("cikti/marka_vs_kategori.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n" + "="*70)
print("OZET: marka aramasinda gorunur, kategori aramasinda gorunmez mi?")
print("="*70)
for k in sonuc:
    kat_top = sum(c["bulunan"] for c in k["kategoriler"])
    tani = "GORUNMEZ" if kat_top == 0 and k["marka_bulunan"] > 0 else "gorunur"
    print(f"  {k['marka']:10s} | marka aramasi: {k['marka_bulunan']:2d} urun | "
          f"kategori aramasi: {kat_top:2d} urun | -> {tani}")
