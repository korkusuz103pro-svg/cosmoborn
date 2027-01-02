# Cosmoborn `v4.1.0` — TÜBİTAK Final Edition

[English](README.md) | **Türkçe**

[![Release](https://img.shields.io/badge/s%C3%BCr%C3%BCm-v4.1.0-768CAA?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/Windows-10%2F11%20x64%20Ta%C5%9F%C4%B1nabilir-546A87?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![JPL DE440](https://img.shields.io/badge/NASA%20JPL%20DE440-45%2F45%20PASS%20(MAE%201.54%E2%80%B2)-9FB3CE?style=flat-square)](docs/benchmarks/jpl-de440-45-checkpoints.json)
[![Gizlilik](https://img.shields.io/badge/Gizlilik-S%C4%B1f%C4%B1r%20Telemetri%20%C3%87evrimd%C4%B1%C5%9F%C4%B1-768CAA?style=flat-square)](PRIVACY.md)

> **Tekrarlanabilir NASA JPL Horizons DE440 doğrulaması, gömülü `.woff2` yazı tipleri, tarihsel IANA/DST desteği ve sıfır telemetri ile %100 çevrimdışı Windows astronomi, 3B Güneş Sistemi ve kültür tarihi gözlemevi.**

![Cosmoborn v4.1.0 Sosyal Önizleme](assets/social-preview.tr.png)

## Neden Cosmoborn?
- **8 Gezegenli Araştırma Düzeyi Efemeris:** NASA JPL Standish Tablo 1 Kepler elemanları (Merkür–Neptün), J2000→tarih presesyonu, **Espenak & Meeus ΔT (`TT − UT1`)**, **IAU 1980 nutasyon (`Δψ`, `Δε`)** ve **GAST**.
- **Tekrarlanabilir NASA JPL DE440 Kanıt Paketi:** [`JSON`](docs/benchmarks/jpl-de440-45-checkpoints.json), [`CSV`](docs/benchmarks/jpl-de440-45-checkpoints.csv) ve bağımsız [`verify_metrics.py`](docs/benchmarks/verify_metrics.py) (**45 ölçüm**, `MAE = 1,54′`, `RMSE = 2,50′`, `Maks = 9,36′`).
- **Tarihsel IANA / DST Desteği:** 2016 öncesi Türkiye kış/yaz saati (`UTC+2`/`UTC+3`) ve küresel IANA saat dilimleri (`resolveHistoricalTzOffset()`).
- **3 Ev Sistemi:** **Placidus**, **Eşit Ev** ve **Tam Burç** (`|φ| > 66°` kutup dairesi otomatik geri dönüşlü).
- **Kozmik Pasaport (`pasaport.html`):** Sıfır fal — canlı uzay sayacı (Planck 2018 CMB `369,82 km/sn`; Yerel Küme `~627 km/sn` ayrı satırda), 45 Hipparcos/Gaia yıldızı, 10.000. gün ve **7 gezegende yaş**.
- **Salt Bilimsel Mod:** Üst menüde Astrofizik/Gözlemevi araçlarını Kültürel/Tarihsel geleneklerden ayıran tek tıkla sunum anahtarı (`18` HTML ekranı: `1` Ana Menü + `17` sıralı gözlemevi ekranı).
- **66 Terimli Sözlük, 5 Takvim Geleneği ve 30 Dil (`ar`, `fa`, `ur` RTL dahil).**

## Ekran Görüntüleri (Anonim `J2000.0` Referans Epoku)
| 60 Takımyıldızlı Gökyüzü Haritası | 3B Güneş Sistemi (Orrery) |
|---|---|
| ![Gökyüzü Haritası](assets/previews/preview_harita.png) | ![3B Orrery](assets/previews/preview_orrery.png) |
| **12 Evli Doğum Açı Çarkı** | **Kozmik Pasaport (7 Gezegen)** |
| ![Açı Çarkı](assets/previews/preview_story.png) | ![Kozmik Pasaport](assets/previews/preview_pasaport.png) |
| **66 Terimli Astronomi Sözlüğü** | **İki Kişilik Uyum & Sinastri** |
| ![Sözlük](assets/previews/preview_sozluk.png) | ![Uyum](assets/previews/preview_uyum.png) |

## İndirme (Windows 10/11 x64 Taşınabilir Değerlendirme)
- **Değerlendirme Kapsamı:** Cihaz başına **3 farklı doğum haritası** + **sınırsız NASA JPL DE440 referans epoku**.
- **Dosya:** `Cosmoborn.4.1.0-GitHub-Trial.exe` (`83,389,592` B / `79.53 MB`)
- **SHA-256:** `542274027E853EE7A793935D68F9985480732DE2F8BEEF497E38EC05868AC483`
- **Doğrulama (PowerShell):**
  ```powershell
  Get-FileHash .\Cosmoborn.4.1.0-GitHub-Trial.exe -Algorithm SHA256
  ```
- **İndirme Sayfası:** https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest
- **Resmî Vitrin:** https://cosmoborn.cosmoborn-tr.workers.dev

> Bu depo yalnızca **dokümantasyon, tekrarlanabilir doğrulama verileri, referans JSON örnekleri, SHA-256 özetleri ve sürüm dosyalarını** barındırır (kaynak kod burada paylaşılmaz).
