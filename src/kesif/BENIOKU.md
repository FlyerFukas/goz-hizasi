# Keşif testleri

Proje başlarken "bu veri gerçekten çekilebiliyor mu?" sorusunu cevaplamak için
yazılmış tek seferlik testler. Üretim akışının parçası değiller; hangi kanalın
erişilebilir olduğunu ve sayfaların nasıl ayrıştırılacağını bulmak için kullanıldılar.

| Dosya | Ne öğretti |
|---|---|
| `kanit_kanallar.py` | 9 e-ticaret sitesinden hangileri düz HTTP ile açılıyor |
| `kanit_trendyol.py` | Trendyol'un Cloudflare challenge döndürdüğü, düz istek çalışmaz |
| `kanit_trendyol_api.py` | Trendyol'un JSON arama API'lerinin kapalı olduğu (403/556) |
| `kanit_n11.py` / `kanit_n11_itemlist.py` | N11'in JSON-LD ItemList ile temiz veri verdiği |
| `kanit_dermo.py` | Dermoeczanem'in JS ile render edildiği, statik HTML'de ürün olmadığı |
| `kanit_rafpayi.py` | Kategori aramasında Bayer + rakibin aynı listede geldiği; projenin fizibilite kanıtı |
