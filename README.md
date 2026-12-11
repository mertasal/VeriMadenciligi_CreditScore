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

## Grup üyeleri ve katkılar

- Üye 1: …
- Üye 2: …
