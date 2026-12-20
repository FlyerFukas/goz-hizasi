# -*- coding: utf-8 -*-
"""Cok kanalli dijital raf taramasi: N11 (dogrudan) + Trendyol (Firecrawl)."""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
import kanal_n11, kanal_trendyol
from markalar import KATEGORILER, bayer_mi, kategori_tipi

def tara(kanallar=("n11", "trendyol"), arama_basina=2, sadece_rekabetci=True):
    tarih = datetime.date.today().isoformat()
    sonuc = {"tarih": tarih, "kayitlar": []}
    for kat, bilgi in KATEGORILER.items():
        tip = kategori_tipi(kat)
        for kelime in bilgi["aramalar"][:arama_basina]:
            for kanal in kanallar:
                # Trendyol pahali (Firecrawl kredisi) - mevzuat kapali kategorileri atla
                if kanal == "trendyol" and sadece_rekabetci and tip != "rekabete_acik":
                    continue
                mod = kanal_n11 if kanal == "n11" else kanal_trendyol
                r = mod.ara(kelime)
                r.update({"kategori": kat, "tip": tip, "bayer_markalari": bilgi["bayer"]})
                n = len(r.get("urunler", []))
                bn = sum(1 for u in r.get("urunler", []) if bayer_mi(u["marka"], u["ad"]))
                print(f"  [{kanal:9s}] {kat:16s} | {kelime:24s} | "
                      f"{r.get('hata') or f'{n:3d} urun, {bn:2d} Bayer'}", flush=True)
                sonuc["kayitlar"].append(r)
    yol = f"veri/tarama_coklu_{tarih}.json"
    json.dump(sonuc, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    top = sum(len(k.get("urunler", [])) for k in sonuc["kayitlar"])
    print(f"\n=> {len(sonuc['kayitlar'])} arama, {top} urun -> {yol}")
    return yol

if __name__ == "__main__":
    print("COK KANALLI DIJITAL RAF TARAMASI\n" + "-"*70, flush=True)
    tara()
