# Cosmoborn `v4.1.1` — TÜBİTAK Final Edition

[English](README.md) | **Türkçe**

[![CI Bütünlük](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/ci.yml/badge.svg)](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/ci.yml)
[![Playwright E2E](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/e2e-lighthouse.yml/badge.svg)](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/e2e-lighthouse.yml)
[![Sürüm](https://img.shields.io/badge/s%C3%BCr%C3%BCm-v4.1.1-768CAA?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/Windows-10%2F11%20x64%20Ta%C5%9F%C4%B1nabilir-546A87?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![JPL DE440](https://img.shields.io/badge/NASA%20JPL%20DE440-108%2F108%20PASS%20(MAE%200.02%E2%80%B2)-9FB3CE?style=flat-square)](docs/benchmarks/jpl-de440-checkpoints.json)
[![Gizlilik](https://img.shields.io/badge/Gizlilik-S%C4%B1f%C4%B1r%20Telemetri%20%C3%87evrimd%C4%B1%C5%9F%C4%B1-768CAA?style=flat-square)](PRIVACY.md)

> **Kurulumsuz Canlı Doğrulama Demosu (Jüri İçin):** **[https://cosmoborn.cosmoborn-tr.workers.dev/lab](https://cosmoborn.cosmoborn-tr.workers.dev/lab)** — `.exe` indirmeden tarayıcıda **108 NASA JPL Horizons DE440 ölçümünü** (canlı hesaplanan `MAE`, `RMSE`, `Maks`), etkileşimli artık-hata grafiğini, CSV/JSON rapor indirmeyi ve 4 anonim yıldız kadranını inceleyin.

> **VSOP87D + ELP-2000/82 + IAU 2000B (`MAE 0,02′`), gömülü `.woff2` yazı tipleri, tarihsel IANA/DST desteği ve sıfır telemetri ile %100 çevrimdışı Windows astronomi, 3B Güneş Sistemi ve kültür tarihi gözlemevi.**

![Cosmoborn v4.1.1 Sosyal Önizleme](assets/social-preview.tr.png)

## 60 Saniyelik Sessiz Tanıtım Akışı
![Cosmoborn 60sn Tanıtım](assets/demo-walkthrough.gif)

## Bilimsel Astronomi ve Kültür Tarihi Ayrımı
Üst menüdeki tek tıkla açılan **Salt Bilimsel Mod (TÜBİTAK / Gözlemevi)** anahtarı, jüri sunumlarında kültürel/tarihsel sekmeleri gizleyerek yalnızca astrofizik ve gök mekaniğini gösterir:

| Katman | Modüller | Bilimsel / Tarihsel Dayanak |
|---|---|---|
| **Astrofizik & Gök Mekaniği** *(Salt Bilimsel Mod)* | 60 Takımyıldızlı Gökyüzü Haritası, 3B Güneş Sistemi (Orrery), Efemeris Laboratuvarı (`/lab`), Kozmik Pasaport (Planck 2018 CMB `369,82 km/sn`; Yerel Küme `~627 km/sn` ayrı satırda), Alacakaranlık & 90 Günlük Olaylar, 66 Terimli Sözlük | VSOP87D, ELP-2000/82, IAU 2000B, NASA JPL DE440, Hipparcos/Gaia |
| **Kültürel & Tarihsel Gelenekler** *(Eğitim Arşivi)* | Tropikal, Ay, Eski Çin (*Wu Xing*), 12 Hayvanlı Eski Türk Takvimi, *İlm-i Ahkâm-ı Nücûm* & *Zîc* geleneği, 100+100 tarihsel figür | Karşılaştırmalı kültür tarihi ve bilim tarihi (falcılık/kehanet içermez) |

## Öne Çıkan Yenilikler (`v4.1.1`)
- **Yay Dakikası Altı Hassasiyet (8 Gezegen + Güneş + Ay):** **VSOP87D** (`1.997` helyosentrik terim, `≥ 1e-6`), **60 terimli ELP-2000/82** Ay teorisi, **IAU 2000B** nutasyon (`77` terim + IAU 2006 eğiklik), **Espenak–Meeus `ΔT`**, **3 iterasyonlu ışık zamanı**, **yıllık aberasyon (`20,49552″`)** ve **FK5 (`−0,09033″`)**.
- **108/108 NASA JPL Horizons DE440 Doğrulaması:** 12 epok (1930–2035; kutup `|φ|>66°`, güney yarımküre ve 2016 öncesi Türkiye yaz/kış DST dahil) × 9 gök cisminde **`MAE = 0,02′` (`1,03″`)**, **`RMSE = 0,03′`**, **`Maks = 0,15′`** (Satürn `9,36′ → 0,01′`, **850 kat iyileşme**).
- **%100 Çevrimdışı 0-Paket Kanıtı:** Windows `Get-NetTCPConnection` ile `EXTERNAL_CONNECTIONS=0` (yalnızca `127.0.0.1` loopback); yeniden üretim adımları [`docs/offline-proof.md`](docs/offline-proof.md) içinde.
- **3 Ev Sistemi & Tarihsel IANA/DST:** Placidus, Eşit Ev ve Tam Burç (`|φ| > 66°` kutup dairesi otomatik geri dönüşlü), `18` HTML ekranı (`1` Ana Menü + `17` sıralı gözlemevi ekranı), **30 dil (`ar`, `fa`, `ur` RTL dahil)**.

## Güven ve Doğrulama (0 TL Bütçe Paketi)
- **Metodoloji & Sınırlılıklar:** [`docs/methodology.md`](docs/methodology.md) · [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md)
- **Açık Doğrulama Paketi (108 Ölçüm):** [`jpl-de440-checkpoints.json`](docs/benchmarks/jpl-de440-checkpoints.json) · [`jpl-de440-checkpoints.csv`](docs/benchmarks/jpl-de440-checkpoints.csv) · [`verify_metrics.py`](docs/benchmarks/verify_metrics.py) (bağımsız Python 3 doğrulayıcı, CI’da çalışır)
- **Referans (Golden) Test Örnekleri:** [`istanbul_j2000.json`](examples/istanbul_j2000.json) · [`reykjavik_polar.json`](examples/reykjavik_polar.json) · [`sydney_southern.json`](examples/sydney_southern.json) · [`tromso-polar-fallback.json`](examples/tromso-polar-fallback.json)
- **Çevrimdışı Kanıt, Kullanılabilirlik & Lighthouse:** [`docs/offline-proof.md`](docs/offline-proof.md) · [`docs/EVALUATION.md`](docs/EVALUATION.md) *(uydurma veri yok — tüm katılımcı hücreleri `[VERİ GİRİLECEK]`)* · [`lighthouse-summary.md`](docs/benchmarks/lighthouse-summary.md)

### NASA JPL Horizons DE440 Artık Hataları (12 Epoktan 5 Ana Epok — 108 Ölçümün Tamamı `docs/benchmarks/` Altında)
| Epok | UTC | Güneş | Ay | Mer | Ven | Mar | Jüp | Sat | Ura | Nep |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| J2000.0 | `2000-01-01 12:00` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,02′` |
| 2024 Ekinoks | `2024-03-20 03:06` | `0,01′` | `0,07′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,01′` | `0,04′` | `0,04′` |
| 2024 Tutulma | `2024-04-08 18:18` | `0,01′` | `0,00′` | `0,01′` | `0,01′` | `0,01′` | `0,00′` | `0,01′` | `0,03′` | `0,03′` |
| 2020 Kavuşum | `2020-12-21 18:20` | `0,01′` | `0,08′` | `0,00′` | `0,00′` | `0,01′` | `0,01′` | `0,01′` | `0,03′` | `0,03′` |
| 1969 Apollo 11 | `1969-07-20 20:17` | `0,00′` | `0,02′` | `0,00′` | `0,00′` | `0,01′` | `0,00′` | `0,00′` | `0,01′` | `0,01′` |

*12 epok / 108 ölçüm özeti (1930–2035): `MAE = 0,02′`, `RMSE = 0,03′`, `Maks = 0,15′` (Ay, 2035 Tutulması).*

## Ekran Görüntüleri (Anonim `J2000.0` Referans Epoku)
| 60 Takımyıldızlı Gökyüzü Haritası | 3B Güneş Sistemi (Orrery) |
|---|---|
| ![Gökyüzü Haritası](assets/previews/preview_harita.png) | ![3B Orrery](assets/previews/preview_orrery.png) |
| **12 Evli Doğum Açı Çarkı** | **Kurulumsuz Canlı `/lab` JPL Doğrulaması** |
| ![Açı Çarkı](assets/previews/preview_story.png) | ![Canlı Lab](assets/previews/preview_lab.png) |
| **Kozmik Pasaport (7 Gezegen)** | **66 Terimli Astronomi Sözlüğü** |
| ![Kozmik Pasaport](assets/previews/preview_pasaport.png) | ![Sözlük](assets/previews/preview_sozluk.png) |

## İndirme (Windows 10/11 x64 Taşınabilir Değerlendirme)
- **Değerlendirme Kapsamı:** Cihaz başına **3 farklı doğum haritası** + **12 NASA JPL DE440 bilimsel referans epokuna sınırsız erişim**.
- **Dosya:** `Cosmoborn.4.1.1-GitHub-Trial.exe` (`83,435,265` B / `79.57 MB`)
- **SHA-256:** `84512EFD84DA2435FBE0C732DA9DDBEE8895BE3418577835158F0846E238D513`
- **VirusTotal Raporu:** [SHA-256 özetini VirusTotal’da doğrula](https://www.virustotal.com/gui/file/84512EFD84DA2435FBE0C732DA9DDBEE8895BE3418577835158F0846E238D513)
- **PowerShell Doğrulama Komutu:**
  ```powershell
  Get-FileHash .\Cosmoborn.4.1.1-GitHub-Trial.exe -Algorithm SHA256
  ```
- **GitHub Artifact Attestation (SLSA Derleme Kanıtı):**
  ```bash
  gh attestation verify Cosmoborn.4.1.1-GitHub-Trial.exe --repo korkusuz103pro-svg/cosmoborn
  ```
- **SmartScreen Bilgilendirmesi:** *Ticari kod imzalama sertifikası henüz kullanılmadığı için Windows SmartScreen 'Bilinmeyen yayımcı' uyarısı gösterebilir. Çalıştırmadan önce SHA-256 özetini ve VirusTotal raporunu doğrulayabilirsiniz.*
- **İndirme Sayfası:** https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest
- **Resmî Vitrin & Canlı Lab:** https://cosmoborn.cosmoborn-tr.workers.dev · https://cosmoborn.cosmoborn-tr.workers.dev/lab

> Bu depo yalnızca **dokümantasyon, tekrarlanabilir doğrulama verileri, referans JSON örnekleri, otomatik kalite kapıları, SHA-256 özetleri ve sürüm dosyalarını** barındırır (uygulama kaynak kodu burada paylaşılmaz).
