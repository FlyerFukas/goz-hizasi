# -*- coding: utf-8 -*-
"""Trendyol'un JSON arama API'si Cloudflare disinda mi?"""
import sys, json, requests
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
B = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
     "Accept":"application/json","Accept-Language":"tr-TR,tr;q=0.9","Referer":"https://www.trendyol.com/"}
ADAYLAR = [
 "https://apigw.trendyol.com/discovery-web-searchgw-service/v2/api/infinite-scroll/sr?q=bepanthol&storefrontId=1&culture=tr-TR",
 "https://public.trendyol.com/discovery-web-searchgw-service/v2/api/infinite-scroll/sr?q=bepanthol&storefrontId=1&culture=tr-TR",
 "https://apigw.trendyol.com/discovery-sfint-websearch-service/api/search?q=bepanthol&storefrontId=1&culture=tr-TR",
]
for u in ADAYLAR:
    try:
        r = requests.get(u, headers=B, timeout=20)
        tip = r.headers.get("content-type","")[:40]
        print(f"HTTP {r.status_code} | {len(r.text):>9,} kr | {tip} | {u.split('/')[2]}{u.split('?')[0].split(u.split('/')[2])[1][:45]}")
        if r.status_code == 200 and "json" in tip:
            d = r.json()
            urunler = (d.get("result") or {}).get("products") or d.get("products") or []
            print(f"   --> {len(urunler)} URUN")
            for p in urunler[:6]:
                pr = p.get("price") or {}
                sp = pr.get("sellingPrice");  sp = sp.get("value") if isinstance(sp,dict) else sp
                rs = p.get("ratingScore") or {}
                print(f"   {str((p.get('brand') or {}).get('name'))[:12]:12s} | {str(p.get('name'))[:46]:46s} | {sp} TL | puan {rs.get('averageRating')} ({rs.get('totalCount')} yorum)")
            break
    except Exception as e:
        print(f"HATA {type(e).__name__}: {str(e)[:70]}")
