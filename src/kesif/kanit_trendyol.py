# -*- coding: utf-8 -*-
"""Kanit testi: Trendyol'dan gercek Bayer CH urun verisi cekilebiliyor mu?"""
import sys, re, json, requests
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

BASLIK = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9",
}

def arama_cek(kelime):
    url = f"https://www.trendyol.com/sr?q={requests.utils.quote(kelime)}"
    r = requests.get(url, headers=BASLIK, timeout=25)
    print(f"[{kelime}] HTTP {r.status_code} | {len(r.text):,} karakter")
    if r.status_code != 200:
        return None, r.text[:300]
    for desen in (r"__SEARCH_APP_INITIAL_STATE__\s*=\s*(\{.*?\});",
                  r"__SEARCH_APP_INITIAL_STATE__\s*=\s*(\{.*?\})\s*</script>"):
        m = re.search(desen, r.text, re.DOTALL)
        if m:
            try: return json.loads(m.group(1)), None
            except json.JSONDecodeError as e: return None, f"JSON parse hatasi: {e}"
    anahtarlar = re.findall(r"window\.(__[A-Z_]+__)", r.text)
    return None, f"initial state bulunamadi. Sayfadaki state anahtarlari: {sorted(set(anahtarlar))[:8]}"

def urunleri_yaz(state, limit=6):
    urunler = (state.get("products") or
               (state.get("searchResult") or {}).get("products") or [])
    print(f"  -> {len(urunler)} urun bulundu")
    for u in urunler[:limit]:
        marka = (u.get("brand") or {}).get("name", "?")
        ad = (u.get("name") or "?")[:52]
        fiyat = (u.get("price") or {}).get("sellingPrice", {})
        fiyat = fiyat.get("text") if isinstance(fiyat, dict) else fiyat
        puan = (u.get("ratingScore") or {}).get("averageRating")
        yorum = (u.get("ratingScore") or {}).get("totalCount") or u.get("commentCount")
        satici = (u.get("merchant") or {}).get("name") or (u.get("merchantName"))
        print(f"     {marka:14s} | {ad:52s} | {str(fiyat):>12s} | puan {puan} | {yorum} yorum | {satici}")

for kelime in ["bepanthol", "redoxon", "supradyn"]:
    state, hata = arama_cek(kelime)
    if state: urunleri_yaz(state)
    else: print(f"  !! {hata}")
    print()
