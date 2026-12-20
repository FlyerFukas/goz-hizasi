# -*- coding: utf-8 -*-
"""Skor JSON'undan tek sayfalik HTML pano uretir (Artifact formatinda)."""
import sys, os, json, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from markalar import ad_goster
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

def oku(desen):
    d = sorted(glob.glob(desen))
    return json.load(open(d[-1], encoding="utf-8")) if d else None

skor = oku("cikti/skor_*.json")
mvk  = oku("cikti/marka_vs_kategori.json") or []
acik = {k: v for k, v in skor["kategoriler"].items() if v["tip"] == "rekabete_acik"}
kapali = {k: v for k, v in skor["kategoriler"].items() if v["tip"] == "mevzuat_kapali"}
ozet = skor["ozet"]
E = html.escape

def vir(deger, birim=""):
    """Turkce ondalik ayraci: 8.2 -> 8,2"""
    if deger is None: return "-"
    return f"{deger}".replace(".", ",") + birim

# ---------- SVG: kategori raf payi (yatay raf cubuklari) ----------
def raf_grafigi(veri):
    sirali = sorted(veri.items(), key=lambda x: x[1]["raf_payi"])
    satir_h, etiket_g, sag = 34, 148, 54
    gen, yuk = 720, len(sirali) * satir_h + 34
    olcek = gen - etiket_g - sag
    enb = 20  # eksen tavani %20
    p = [f'<svg viewBox="0 0 {gen} {yuk}" role="img" aria-label="Kategori bazlı organik dijital raf payı" style="width:100%;height:auto">']
    for t in range(0, enb + 1, 5):
        x = etiket_g + olcek * t / enb
        p.append(f'<line x1="{x:.1f}" y1="16" x2="{x:.1f}" y2="{len(sirali)*satir_h+16}" '
                 f'stroke="var(--cizgi)" stroke-width="1"/>')
        p.append(f'<text x="{x:.1f}" y="{yuk-4}" fill="var(--murekkep-3)" font-size="11" '
                 f'text-anchor="middle" font-family="var(--mono)">%{t}</text>')
    for i, (ad, s) in enumerate(sirali):
        y = 16 + i * satir_h
        pay = s["raf_payi"]
        w = max(olcek * pay / enb, 2.5)
        kritik = pay < 1
        renk = "var(--uyari)" if kritik else "var(--vurgu)"
        p.append(f'<text x="{etiket_g-10}" y="{y+16}" fill="var(--murekkep-2)" font-size="12.5" '
                 f'text-anchor="end">{E(ad_goster(ad))}</text>')
        p.append(f'<rect x="{etiket_g}" y="{y+5}" width="{olcek}" height="15" rx="2" fill="var(--raf-bos)"/>')
        p.append(f'<rect x="{etiket_g}" y="{y+5}" width="{w:.1f}" height="15" rx="2" fill="{renk}">'
                 f'<title>{E(ad_goster(ad))}: %{vir(pay)} organik raf payı: {s["bayer"]}/{s["toplam"]} ürün</title></rect>')
        etk = "YOK" if kritik else f"%{vir(pay)}"
        p.append(f'<text x="{etiket_g+w+8:.1f}" y="{y+17}" fill="{renk}" font-size="12" '
                 f'font-weight="600" font-family="var(--mono)">{etk}</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- SVG: marka aramasi vs kategori aramasi ----------
def mvk_grafigi(veri):
    if not veri: return ""
    gen, satir_h = 720, 68
    etiket_g, sag = 108, 60
    olcek = gen - etiket_g - sag
    enb = max(max(k["marka_bulunan"], sum(c["bulunan"] for c in k["kategoriler"])) for k in veri) or 1
    yuk = len(veri) * satir_h + 20
    p = [f'<svg viewBox="0 0 {gen} {yuk}" role="img" aria-label="Marka araması ve kategori araması karşılaştırması" style="width:100%;height:auto">']
    for i, k in enumerate(veri):
        y = 10 + i * satir_h
        kat = sum(c["bulunan"] for c in k["kategoriler"])
        kat_top = sum(c["toplam"] for c in k["kategoriler"])
        p.append(f'<text x="{etiket_g-12}" y="{y+30}" fill="var(--murekkep)" font-size="14" '
                 f'font-weight="600" text-anchor="end">{E(k["marka"])}</text>')
        for j, (deger, toplam, renk, etiket) in enumerate([
                (k["marka_bulunan"], k["marka_toplam"], "var(--vurgu)", "marka araması"),
                (kat, kat_top, "var(--uyari)", "kategori araması")]):
            yy = y + j * 24
            w = max(olcek * deger / enb, 1.5)
            p.append(f'<rect x="{etiket_g}" y="{yy+4}" width="{w:.1f}" height="15" rx="2" fill="{renk}">'
                     f'<title>{E(k["marka"])}, {etiket}: {deger} ürün / {toplam} organik sonuç</title></rect>')
            gosterim = f'{deger}' if deger else '0'
            p.append(f'<text x="{etiket_g+w+8:.1f}" y="{yy+16}" fill="{renk}" font-size="12" '
                     f'font-weight="600" font-family="var(--mono)">{gosterim}</text>')
            p.append(f'<text x="{etiket_g+w+34:.1f}" y="{yy+16}" fill="var(--murekkep-3)" '
                     f'font-size="10.5">{etiket}</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- tablo satirlari ----------
def kategori_satirlari(veri):
    s = []
    for ad, k in sorted(veri.items(), key=lambda x: x[1]["raf_payi"]):
        kn = k["kanallar"]
        n11 = f'%{vir(kn["n11"]["raf_payi"])}' if "n11" in kn else "-"
        ty  = f'%{vir(kn["trendyol"]["raf_payi"])}' if "trendyol" in kn else "-"
        fe  = f'{vir(k["fiyat_endeksi"])}x' if k["fiyat_endeksi"] else "-"
        fe_sinif = "yuksek" if k["fiyat_endeksi"] and k["fiyat_endeksi"] > 1.4 else ""
        rl  = f'{k["rakipler"][0][0]} <span class="ufak">({k["rakipler"][0][1]})</span>' if k["rakipler"] else "-"
        gh  = f'{k["goz_hizasinda"]}/{k["bayer"]}'
        gh_sinif = "kotu" if k["bayer"] and k["goz_hizasinda"] == 0 else ""
        durum = ("kritik" if k["bayer"] == 0 else "izle" if k["raf_payi"] < 8 else "iyi")
        rozet = {"kritik": "Bulunurluk yok", "izle": "İzlemede", "iyi": "Rafta"}[durum]
        s.append(f'''<tr>
 <th scope="row">{E(ad_goster(ad))}</th>
 <td class="sayi vurgulu">%{vir(k["raf_payi"])}</td>
 <td class="sayi">{n11}</td><td class="sayi">{ty}</td>
 <td class="sayi {gh_sinif}">{gh}</td>
 <td class="sayi {fe_sinif}">{fe}</td>
 <td>{rl}</td>
 <td><span class="rozet {durum}">{rozet}</span></td></tr>''')
    return "\n".join(s)

def vitrin_satirlari(veri):
    s = []
    for ad, k in sorted(veri.items(), key=lambda x: -x[1]["vitrin"]["adet"]):
        v = k["vitrin"]
        if not v["adet"]: continue
        mk = ", ".join(f'{m} <span class="ufak">({n})</span>' for m, n in v["markalar"][:3])
        sinif = "kotu" if v["bayer_adet"] == 0 else ""
        s.append(f'<tr><th scope="row">{E(ad_goster(ad))}</th><td class="sayi">{v["adet"]}</td>'
                 f'<td class="sayi {sinif}">{v["bayer_adet"]}</td><td>{mk}</td></tr>')
    return "\n".join(s)

def arama_tuzaklari(veri):
    s = []
    for ad, k in sorted(veri.items()):
        ar = sorted(k["aramalar"].items(), key=lambda x: x[1]["raf_payi"])
        if len(ar) < 2 or ar[-1][1]["raf_payi"] - ar[0][1]["raf_payi"] < 5: continue
        d, y = ar[0], ar[-1]
        s.append(f'''<div class="tuzak">
 <div class="tuzak-kat">{E(ad_goster(ad))}</div>
 <div class="tuzak-cift">
  <div class="tuzak-yan kotu-yan"><code>{E(d[0])}</code>
   <strong>%{vir(d[1]["raf_payi"])}</strong><span>{d[1]["bayer"]}/{d[1]["toplam"]} ürün</span></div>
  <div class="tuzak-ok" aria-hidden="true">→</div>
  <div class="tuzak-yan iyi-yan"><code>{E(y[0])}</code>
   <strong>%{vir(y[1]["raf_payi"])}</strong><span>{y[1]["bayer"]}/{y[1]["toplam"]} ürün</span></div>
 </div>
 <div class="tuzak-fark">Aynı kategori, {vir(round(y[1]["raf_payi"]-d[1]["raf_payi"],1))} puan fark</div></div>''')
    return "\n".join(s) or '<p class="bos">Bu taramada eşik üstü fark bulunmadı.</p>'

# basligi tasiyan bulgu
# Kategori aramasinda hic gorunmeyen markalar arasindan, marka aramasindaki
# urun sayisi EN YUKSEK olani sec: kontrast ne kadar buyukse bulgu o kadar carpici.
_adaylar = [k for k in mvk
            if sum(c["bulunan"] for c in k["kategoriler"]) == 0 and k["marka_bulunan"] > 0]
kritik_marka = max(_adaylar, key=lambda k: k["marka_bulunan"]) if _adaylar else None

# ---------- sablonu doldur ----------
ham = oku("veri/tarama_coklu_*.json")
arama_sayisi = len(ham["kayitlar"]) if ham else 0

bm = kritik_marka or (mvk[0] if mvk else {})
bm_kat = (bm.get("kategoriler") or [{}])[0]
toplam_urun = sum(v["toplam"] for v in skor["kategoriler"].values())

degerler = {
    "__TARIH__": skor["tarih"],
    "__ARAMA__": str(arama_sayisi),
    "__TOPLAM_URUN__": f"{toplam_urun:,}".replace(",", "."),
    "__ORT_PAY__": str(ozet.get("ortalama_raf_payi", "-")).replace(".", ","),
    "__KAT_SAYI__": str(len(acik)),
    "__SIFIR_SAYI__": str(len(ozet.get("sifir_kategoriler", []))),
    "__BM_AD__": bm.get("marka", ""),
    "__BMS__": str(bm.get("marka_bulunan", 0)),
    "__BM__": bm.get("marka_arama", ""),
    "__BKA__": bm_kat.get("arama", ""),
    "__BKT__": str(bm_kat.get("toplam", 0)),
    "__RAF_GRAFIK__": raf_grafigi(acik),
    "__MVK_GRAFIK__": mvk_grafigi(mvk),
    "__KATEGORI_SATIRLARI__": kategori_satirlari(acik),
    "__VITRIN_SATIRLARI__": vitrin_satirlari(acik),
    "__TUZAKLAR__": arama_tuzaklari(acik),
}

# Gezilebilir katmanin verisi: yoksa uretilir, sonra sablona gomulur
import pano_veri
if not os.path.exists("cikti/kesif_verisi.json"):
    pano_veri.uret()
degerler["__KESIF_VERISI__"] = open("cikti/kesif_verisi.json", encoding="utf-8").read()

kok = os.path.dirname(os.path.abspath(__file__))
sayfa = open(os.path.join(kok, "sablon.html"), encoding="utf-8").read()
for anahtar, deger in degerler.items():
    sayfa = sayfa.replace(anahtar, deger)

kalan = [a for a in degerler if a in sayfa]
if kalan:
    print("UYARI - doldurulmamis yer tutucu:", kalan)

os.makedirs("cikti", exist_ok=True)
open("cikti/pano.html", "w", encoding="utf-8").write(sayfa)
print(f"-> cikti/pano.html ({len(sayfa):,} karakter)")
print(f"   baslik bulgu: {bm.get('marka')} | marka aramasi {bm.get('marka_bulunan')} urun"
      f" vs kategori '{bm_kat.get('arama')}' 0/{bm_kat.get('toplam')}")
print(f"   kategori: {len(acik)} | ortalama organik pay: %{ozet.get('ortalama_raf_payi')}"
      f" | toplam urun: {toplam_urun}")
