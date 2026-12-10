"""Bütün notebook'ların ortak kullandığı sabitler ve fonksiyonlar.

Deney I ve Deney II'nin AYNI ayrımı, AYNI model parametrelerini ve AYNI
metrikleri kullanması ödevin kuralı. Bu yüzden üçü de burada tek yerde
tanımlı; iki deney de bu dosyadan çağırıyor.
"""
from pathlib import Path

from sklearn.metrics import (accuracy_score, balanced_accuracy_score, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import GroupShuffleSplit

# Proje kök klasörü (bu dosya src/ içinde, bir üst klasör kök)
KOK = Path(__file__).resolve().parent.parent

HAM_VERI = KOK / "data" / "raw" / "train.csv"      # Kaggle'dan inen orijinal dosya
ISLENMIS_KLASOR = KOK / "data" / "processed"       # Ön işlenmiş veri buraya yazılacak
SEKIL_KLASOR = KOK / "outputs" / "figures"         # Grafikler
TABLO_KLASOR = KOK / "outputs" / "tables"          # İstatistik ve sonuç tabloları
AYRIM_DOSYASI = ISLENMIS_KLASOR / "ayrim.csv"      # Her ID'nin train mi test mi olduğu

SEED = 42           # Her yerde aynı rastgelelik -> sonuçlar tekrarlanabilir
TEST_ORANI = 0.20   # Müşterilerin %20'si test tarafına
HEDEF = "Credit_Score"
GRUP = "Customer_ID"  # Ayrım bu kolona göre yapılacak (aynı müşteri iki tarafa düşmesin)

# Grafiklerde sabit sınıf sırası ve renkleri (renk körlüğü için doğrulanmış palet)
SINIF_SIRASI = ["Poor", "Standard", "Good"]
SINIF_RENK = {"Poor": "#f47230", "Standard": "#257de0", "Good": "#00b894"}

# Gradient Boosting parametreleri: iki deneyde birebir aynı
MODEL_PARAMETRELERI = {
    "n_estimators": 100,     # ardışık kurulan ağaç sayısı
    "learning_rate": 0.1,    # her ağacın katkısı (küçükse daha yavaş, temkinli öğrenir)
    "max_depth": 3,          # her ağacın en fazla derinliği
    "random_state": SEED,
}


def musteri_bazli_ayrim(df):
    """Customer_ID'ye göre %80 / %20 ayrım.

    Aynı müşterinin 8 ayı ya tamamen train'e ya tamamen test'e düşer.
    Döndürür: (train satırlarının index'i, test satırlarının index'i)
    """
    ayirici = GroupShuffleSplit(n_splits=1, test_size=TEST_ORANI, random_state=SEED)
    train_konum, test_konum = next(ayirici.split(df, groups=df[GRUP]))
    return df.index[train_konum], df.index[test_konum]


def metrikleri_hesapla(y_gercek, y_tahmin, y_olasilik, siniflar):
    """Ödevdeki sınıflandırma metrikleri.

    Precision, recall ve F1 'macro': her sınıf için ayrı hesaplanıp eşit
    ağırlıkla ortalanır (dengesiz veride küçük sınıf da eşit sayılır).
    ROC-AUC 'one-vs-rest': her sınıf diğer ikisine karşı.
    y_olasilik sütunları `siniflar` sırasında olmalı (model.classes_).
    """
    return {
        "accuracy": accuracy_score(y_gercek, y_tahmin),
        "balanced_accuracy": balanced_accuracy_score(y_gercek, y_tahmin),
        "precision_macro": precision_score(y_gercek, y_tahmin, average="macro", zero_division=0),
        "recall_macro": recall_score(y_gercek, y_tahmin, average="macro", zero_division=0),
        "f1_macro": f1_score(y_gercek, y_tahmin, average="macro", zero_division=0),
        "roc_auc_ovr_macro": roc_auc_score(y_gercek, y_olasilik, multi_class="ovr",
                                           average="macro", labels=list(siniflar)),
    }
