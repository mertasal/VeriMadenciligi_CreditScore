"""Bütün notebook'ların ortak kullandığı sabitler.

Burada sadece dosya yolları ve sabit seed var. Veri temizleme ve
train/test ayrımı kodunu notebook'larda beraber yazacağız.
"""
from pathlib import Path

# Proje kök klasörü (bu dosya src/ içinde, bir üst klasör kök)
KOK = Path(__file__).resolve().parent.parent

HAM_VERI = KOK / "data" / "raw" / "train.csv"      # Kaggle'dan inen orijinal dosya
ISLENMIS_KLASOR = KOK / "data" / "processed"       # Ön işlenmiş veri buraya yazılacak
SEKIL_KLASOR = KOK / "outputs" / "figures"         # Grafikler
TABLO_KLASOR = KOK / "outputs" / "tables"          # İstatistik ve sonuç tabloları

SEED = 42           # Her yerde aynı rastgelelik -> sonuçlar tekrarlanabilir
TEST_ORANI = 0.20   # Müşterilerin %20'si test tarafına
HEDEF = "Credit_Score"
GRUP = "Customer_ID"  # Ayrım bu kolona göre yapılacak (aynı müşteri iki tarafa düşmesin)
