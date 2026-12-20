# -*- coding: utf-8 -*-
"""Bayer Consumer Health portfoyu ve kategori bazli rakip haritasi."""

BAYER_MARKALARI = {
    "bepanthol": "Bepanthol", "bepanthen": "Bepanthol", "bepanjel": "Bepanthol",
    "redoxon": "Redoxon", "supradyn": "Supradyn", "berocca": "Berocca",
    "canesten": "Canesten", "aspirin": "Aspirin", "aleve": "Aleve",
    "priorin": "Priorin", "elevit": "Elevit", "rennie": "Rennie",
    "iberogast": "Iberogast", "sensiderm": "Bepanthol", "sensidaily": "Bepanthol",
}

# Bayer markasi -> icinde yaristigi kategoriler (arama kelimeleri)
KATEGORILER = {
    "Bebek Bakim":      {"aramalar": ["pişik kremi", "bebek pişik", "bebek bakım kremi"],
                         "bayer": ["Bepanthol"]},
    "Yara Bakim":       {"aramalar": ["yara kremi", "yara jeli", "yanık kremi"],
                         "bayer": ["Bepanthol"]},
    "Nemlendirici":     {"aramalar": ["nemlendirici krem", "vücut losyonu", "el kremi"],
                         "bayer": ["Bepanthol"]},
    "Atopik / Egzama":  {"aramalar": ["egzama kremi", "atopik dermatit krem"],
                         "bayer": ["Bepanthol"]},
    "C Vitamini":       {"aramalar": ["c vitamini", "vitamin c efervesan", "c vitamini 1000 mg"],
                         "bayer": ["Redoxon"]},
    "Multivitamin":     {"aramalar": ["multivitamin", "multivitamin mineral", "enerji vitamini"],
                         "bayer": ["Supradyn", "Berocca"]},
    "Cocuk Vitamini":   {"aramalar": ["çocuk vitamini", "çocuk multivitamin"],
                         "bayer": ["Supradyn"]},
    "Sac Sagligi":      {"aramalar": ["saç dökülmesi vitamini", "biotin", "saç vitamini"],
                         "bayer": ["Priorin"]},
    "Hamilelik":        {"aramalar": ["hamile vitamini", "folik asit", "gebelik vitamini"],
                         "bayer": ["Elevit"]},
    "Kadin Sagligi":    {"aramalar": ["mantar kremi", "vajinal mantar"],
                         "bayer": ["Canesten"]},
    "Agri Kesici":      {"aramalar": ["ağrı kesici", "baş ağrısı ilacı"],
                         "bayer": ["Aspirin", "Aleve"]},
    "Sindirim":         {"aramalar": ["mide yanması", "antasit", "hazımsızlık"],
                         "bayer": ["Rennie", "Iberogast"]},
}

def bayer_mi(marka, ad=""):
    """Marka alani guvenilmez olabilir; urun adinda da ara."""
    metin = f"{marka or ''} {ad or ''}".lower()
    for anahtar, isim in BAYER_MARKALARI.items():
        if anahtar in metin:
            return isim
    return None


# --- Mevzuat katmani ---------------------------------------------------------
# Turkiye'de ruhsatli beseri tibbi urunlerin (ilac) internetten satisi YASAKTIR.
# Bu markalarin online rafta gorunmemesi bir "eksiklik" degil, hukuki zorunluluktur.
# Takviye edici gida (TEG) ve kozmetik urunler online satilabilir - asil rekabet orada.
ONLINE_SATILABILIR = {
    "Bepanthol": "kozmetik / tibbi cihaz",
    "Redoxon":   "takviye edici gida",
    "Supradyn":  "takviye edici gida",
    "Berocca":   "takviye edici gida",
    "Priorin":   "takviye edici gida",
}
ONLINE_SATILAMAZ = {
    "Aspirin":   "ruhsatli ilac",
    "Aleve":     "ruhsatli ilac",
    "Canesten":  "ruhsatli ilac",
    "Rennie":    "ruhsatli ilac",
    "Iberogast": "ruhsatli ilac",
    # DOGRULAMA (2026-09-08): Elevit Pronatal Turkiye'de "film kapli tablet" ruhsatli
    # beseri tibbi urun olarak kayitli (ilacrehberi.com, vademecumonline.com.tr,
    # ilacabak.com listelerinde). Ecza deposu kanaliyla satiliyor -> internetten
    # satisi yasak. Online rafta gorunmemesi BEKLENEN durumdur, eksiklik degildir.
    "Elevit":    "ruhsatli ilac",
}

def kategori_tipi(kat):
    """Kategori online rekabete acik mi, yoksa mevzuat geregi kapali mi?"""
    bayerler = KATEGORILER.get(kat, {}).get("bayer", [])
    if not bayerler:
        return "bilinmiyor"
    if all(b in ONLINE_SATILAMAZ for b in bayerler):
        return "mevzuat_kapali"
    if any(b in ONLINE_SATILABILIR for b in bayerler):
        return "rekabete_acik"
    return "karma"


# Kod ici kategori anahtarlari ASCII tutulur (dosya adi / JSON anahtari guvenligi icin);
# rapor ve panoda gosterilecek Turkce karsiliklari burada.
GORUNEN_AD = {
    "Bebek Bakim": "Bebek Bakım",
    "Yara Bakim": "Yara Bakım",
    "Nemlendirici": "Nemlendirici",
    "Atopik / Egzama": "Atopik / Egzama",
    "C Vitamini": "C Vitamini",
    "Multivitamin": "Multivitamin",
    "Cocuk Vitamini": "Çocuk Vitamini",
    "Sac Sagligi": "Saç Sağlığı",
    "Hamilelik": "Hamilelik",
    "Kadin Sagligi": "Kadın Sağlığı",
    "Agri Kesici": "Ağrı Kesici",
    "Sindirim": "Sindirim",
}

def ad_goster(anahtar):
    return GORUNEN_AD.get(anahtar, anahtar)
