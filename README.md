# Veri Madenciliği Projesi — Credit Score Classification + Gradient Boosting

BANÜ Bilgisayar Mühendisliği, Veri Madenciliği (2026–2027 Güz), Dr. Öğr. Üyesi Bahar Milani.

- **Veri seti:** [Credit Score Classification (Kaggle)](https://www.kaggle.com/datasets/parisrohan/credit-score-classification), lisans CC0-1.0
- **Problem:** Sınıflandırma, hedef `Credit_Score` (Good / Standard / Poor)
- **Algoritma:** `sklearn.ensemble.GradientBoostingClassifier` (n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42), iki deneyde aynı
- **Ayrım:** `GroupShuffleSplit` ile `Customer_ID`'ye göre %80 / %20, seed 42

## Kurulum

```bash
py -3.14 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Veriyi indirmek (Kaggle hesabı gerekir):

```bash
kaggle datasets download -d parisrohan/credit-score-classification -p data/raw --unzip
```

Sadece `data/raw/train.csv` kullanılır (100.000 satır, 28 kolon). `test.csv` etiketsiz olduğu için kullanılmaz.

## Klasörler

| Klasör | İçerik |
|---|---|
| `data/raw/` | Orijinal veri (git'e girmez) |
| `data/processed/` | Ön işlenmiş veri (git'e girmez) |
| `notebooks/` | Sırayla çalıştırılacak notebook'lar |
| `src/` | Ortak sabitler ve yardımcı fonksiyonlar |
| `outputs/figures/`, `outputs/tables/` | Grafikler ve tablolar |
| `sunum/` | Sunum dosyaları |

## Çalıştırma sırası

| Notebook | İçerik | Durum |
|---|---|---|
| `01_eda.ipynb` | Veriyi tanıma, istatistik, görselleştirme, problem tespiti | ☑ |
| `02_deney1_baseline.ipynb` | Minimum düzenleme + Deney I | ☑ |
| `03_preprocessing.ipynb` | Temizleme, benzerlik/uzaklık, dönüştürme, indirgeme | ☑ |
| `04_deney2.ipynb` | Deney II + Deney I ile karşılaştırma | ☑ |
| `05_ek_deneyler.ipynb` | Ablation ve yöntem karşılaştırmaları | ☑ |

Notebook'lar `notebooks/` klasöründen, sırayla çalıştırılmalı: her biri bir öncekinin `data/processed/` çıktısını kullanır. 03 yaklaşık 15 dakika sürer. 04 ve 05'teki uzun eğitimlerin (farklı ayrımlar, ablation vb.) sonuçları `outputs/tables/` içindeki `*_tahminleri.csv` / `*_metrikler.csv` / `04_ayrim_sonuclari.csv` dosyalarına kaydedilir. Bu dosyalar varsa notebook onları okur. Modelleri baştan eğitmek için ilgili hücrede `YENIDEN_HESAPLA = True` yapılır (04: ~15 dk, 05: ~20 dk).

## Sonuçlar (özet)

Bütün sayılar notebook çıktılarından ve `outputs/tables/` içindeki tablolardan alındı.

### Veri kalitesi: önce ve sonra (`03_veri_kalitesi.csv`)

| Ölçüt | Önce | Sonra | Nasıl |
|---|---|---|---|
| Satır sayısı | 100.000 | 100.000 | Hiç satır silinmedi; bozuk değerler müşterinin diğer aylarından düzeltildi |
| Açık eksik hücre (NaN) | 60.071 | 0 | Müşteri içi doldurma (komşu aylar / müşteri medyanı / müşteri modu) |
| Gizli eksik (çöp değer, `NM` vb.) | 53.269 | 0 | Önce NaN yapıldı, sonra dolduruldu |
| Metin olarak saklanan sayısal kolon | 8 | 0 | `_` ekleri silinip sayıya çevrildi |
| Gürültülü / geçersiz değer | 19.928 | 0 | IQR + müşteri medyanları aralığı kuralı, negatif sayımlar; sonra müşteri içi doldurma |
| Tekrarlanan satır | 0 | 0 | Yoktu |
| Kolon sayısı | 28 | 54 | Metinden özellik, encoding, oranlar; Name ve SSN silindi |
| Modele giren özellik | 23 | 12 | Korelasyon tabanlı fazlalık + özellik önemi ile seçim |

### Deney I ve Deney II (`04_ozet.csv`)

Aynı model, aynı parametreler, aynı 20.000 test satırı (2.500 müşteri).

| Metrik | Deney I | Deney II | Fark |
|---|---|---|---|
| Accuracy | 0,700 | 0,713 | +0,013 |
| Balanced accuracy | 0,675 | 0,707 | +0,031 |
| Macro F1 | 0,677 | 0,698 | +0,021 |
| ROC-AUC (OvR, macro) | 0,852 | 0,864 | +0,012 |
| Good F1 (en zayıf sınıf) | 0,602 | 0,651 | +0,050 |

Farkın şans olup olmadığı üç yoldan test edildi:
- **Müşteri bazlı bootstrap:** macro F1 farkının %95 aralığı [+0,014; +0,029].
- **McNemar:** düzelen 932 satıra karşı bozulan 670 satır, p = 7·10⁻¹¹. Bu p-değeri iyimser, çünkü aynı müşterinin 8 ayı bağımsız sayılıyor.
- **5 farklı müşteri ayrımı:** fark her ayrımda pozitif.

Net düzelmenin %60'ı, ham veride Credit_Mix'i `_` olan test satırlarından geldi; bu satırlar test kümesinin %20'si.

### Ek deneyler (`05_ozet.csv`)

- **Ablation:** Deney I'den Deney II'ye toplam +0,021'lik artışın tamamı **müşteri içi doldurma** adımından geliyor. Temizleme (tek başına), özellik üretimi, encoding ve özellik seçimi anlamlı fark yaratmadı. Özellik seçimi 50 özelliği 12'ye indirdi ve kayıp olmadı.
- **Doldurma yöntemleri:** müşterinin kendi aylarını kullanan yöntemler en iyisi. Sabit -999, genel medyan ve IterativeImputer anlamlı olarak kötü. Genel medyan, hiç doldurmamaktan iyi değil.
- **Binning:** hiçbir varyant modeli iyileştirmedi. Az kutulu, denetimsiz kutulama anlamlı olarak kötüleştirdi.
- **Normalizasyon:** Gradient Boosting'in tahminlerinin %100'ü aynı kaldı (ağaçlar ölçeğe duyarsız). KNN'de ise macro F1 yaklaşık +0,11 arttı.
- **Sınıf dengesizliği** (dengeli / yarım ağırlık, SMOTE): Good ve Poor recall'u artıyor, Standard recall'u düşüyor. Balanced accuracy artıyor, accuracy düşüyor, macro F1 ve AUC değişmiyor. Yani karar sınırı kayıyor; model yeni bilgi öğrenmiyor.

**Sonuç:** Bu veride ön işlemenin işe yarayan kısmı, kirli değerleri tespit edip aynı müşterinin diğer aylarından düzeltmek oldu. Gradient Boosting bunu kendi başına yapamıyor. Biçim ve ölçek değişiklikleri ağaç modelini etkilemedi. İyileştirmeyen sonuçlar dahil hepsi raporlandı.

## Teslim edilenler nerede?

| Ödevde istenen | Yer |
|---|---|
| Orijinal veri + link | Kaggle linki yukarıda; `data/raw/train.csv` (indirme komutu "Kurulum"da) |
| Ön işlenmiş veri | `data/processed/islenmis.csv` (03 çalıştırılınca oluşur) |
| Kod + `requirements.txt` | `notebooks/`, `src/ortak.py`, `requirements.txt` |
| İstatistik çıktıları | `outputs/tables/01_*.csv` |
| Görseller | `outputs/figures/` (01: keşif, 03: ön işleme, 04–05: sonuçlar) |
| Model sonuçları | `outputs/tables/02_deney1_*.csv`, `04_deney2_*.csv` |
| Karşılaştırma tabloları ve grafikleri | `outputs/tables/04_*.csv`, `05_*.csv`; `outputs/figures/04_karsilastirma_*.png`, `05_ozet.png` |
| Veri kalitesi karşılaştırma tablosu | `outputs/tables/03_veri_kalitesi.csv`; her işlemin kaydı `03_islem_kaydi.csv` |

## Grup üyeleri ve katkılar

- Üye 1: …
- Üye 2: …
