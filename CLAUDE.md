# Veri Madenciliği Projesi — Credit Score Classification + Gradient Boosting

## Bağlam
- **Ders:** Veri Madenciliği, BANÜ Bilgisayar Mühendisliği, 2026–2027 Güz (Dr. Öğr. Üyesi Bahar Milani)
- **Grup:** 2 kişi. İki üye de tüm kodu, yöntemleri ve sonuçları açıklayabilmeli; notlandırma bireysel.
- **Dil/üslup:** Türkçe, kısa ve net cevap.

## Seçimler
| Alan | Değer |
|---|---|
| Veri seti | Credit Score Classification |
| Link | https://www.kaggle.com/datasets/parisrohan/credit-score-classification |
| Problem | Sınıflandırma (Classification) |
| Algoritma | Gradient Boosting Classifier (`sklearn.ensemble.GradientBoostingClassifier`) |
| Parametreler | n_estimators=100, learning_rate=0.1, max_depth=3 (sklearn varsayılanları); iki deneyde aynı, `random_state` sabit |
| Metrikler | Accuracy, Precision, Recall, F1-Score (macro), Confusion Matrix, ROC-AUC (one-vs-rest), Balanced Accuracy |

Not: Bu veri seti Home Credit Default Risk'ten (başka grubun seçimi olabilir) tamamen farklıdır.

## Veri seti
- **Kullanılacak dosya:** Sadece `train.csv` (100.000 satır, 28 kolon, ~30 MB). `test.csv` (50.000 satır) etiketsiz, kullanılmayacak.
- **Yapı:** 12.500 müşteri × 8 ay (Ocak–Ağustos).
- **Hedef:** `Credit_Score` (Good / Standard / Poor). Yaklaşık %53 Standard, %29 Poor, %18 Good → dengesiz.
- **Kolonlar:** ID, Customer_ID, Month, Name, Age, SSN, Occupation, Annual_Income, Monthly_Inhand_Salary, Num_Bank_Accounts, Num_Credit_Card, Interest_Rate, Num_of_Loan, Type_of_Loan, Delay_from_due_date, Num_of_Delayed_Payment, Changed_Credit_Limit, Num_Credit_Inquiries, Credit_Mix, Outstanding_Debt, Credit_Utilization_Ratio, Credit_History_Age, Payment_of_Min_Amount, Total_EMI_per_month, Amount_invested_monthly, Payment_Behaviour, Monthly_Balance, Credit_Score.

## Bilinen veri problemleri (yaklaşık sayılar; kodla doğrulanacak)
- **Eksik değerler:** Monthly_Inhand_Salary ~15K, Type_of_Loan ~11K, Name ~10K, Credit_History_Age ~9K, Num_of_Delayed_Payment ~7K, Amount_invested_monthly ~4,5K, Num_Credit_Inquiries ve Monthly_Balance birkaç bin.
- **String'e dönmüş sayılar:** Age, Annual_Income, Num_of_Loan, Num_of_Delayed_Payment, Outstanding_Debt, Changed_Credit_Limit, Amount_invested_monthly, Monthly_Balance içinde "_" ekleri ("23_", "34847.84_").
- **Çöp/hatalı değerler:** Occupation "_______" (~7K), Credit_Mix "_" (~20K), Payment_Behaviour "!@9#%8" (~7,6K), Payment_of_Min_Amount "NM" (~12K), Amount_invested_monthly "__10000__", Monthly_Balance "__-333333333...__", SSN "#F%$D@*&8", Changed_Credit_Limit "_".
- **Aykırı değerler:** Age -500…8698; Num_Bank_Accounts (−1, 1700+), Num_Credit_Card ve Num_of_Loan (binlerce, Num_of_Loan'da −100), Interest_Rate (5000+), Num_Credit_Inquiries, Num_of_Delayed_Payment uç değerler.
- **Tutarsızlık:** Aynı müşterinin farklı aylarında yaş, meslek, gelir vb. farklı/çelişkili.
- **Metinden çıkarılacak bilgi:** Credit_History_Age "22 Years and 1 Months" → ay sayısı; Type_of_Loan virgülle ayrılmış liste ("and" içerir) → kredi türü dummy'leri; Payment_Behaviour → harcama seviyesi + ödeme büyüklüğü.
- **Gereksiz özellikler:** ID, Name, SSN (Customer_ID sadece gruplama için).
- **Fazlalık:** Annual_Income ↔ Monthly_Inhand_Salary yüksek korelasyon (korelasyon tabanlı fazlalık analizi).
- **Diğer:** Dengesiz sınıflar, farklı ölçekler, sayısal + kategorik + sıralı (Month) karma türler.
- **Olmayanlar:** Tekrarlanan kayıt neredeyse yok, yüksek boyut yok, tek kaynak. **Yapay hata eklemek ödevde yasak**; bunlar uydurulmayacak.

## Ödevin zorunlu yapısı
### Deney I — Ön işleme öncesi (baseline)
Ham veri → tanıma → istatistik → görselleştirme → problem tespiti → train/test ayrımı → Gradient Boosting → metrikler.
- sklearn GBC NaN ve string kabul etmez. Sadece **zorunlu minimum düzenleme** yapılır (örn. "_" soyup sayıya çevirme, NaN'ı basit sabitle doldurma, kategoriklere basit label encoding) ve sunumda açıkça belirtilir.

### Deney II — Ön işleme sonrası
Temizleme → benzerlik/uzaklık → normalizasyon → dönüştürme → ayrıklaştırma/düzleştirme → indirgeme → özellik seçimi → yeniden analiz ve görselleştirme → AYNI model ve parametreler → metrikler → Deney I ile karşılaştırma.

### Kritik kurallar
- Aynı algoritma, parametreler, protokol, metrikler ve **aynı test gözlemleri**.
- **Train/test ayrımı Customer_ID'ye göre** (`GroupShuffleSplit`, ör. %80/%20, sabit seed); aynı müşteri iki tarafa düşmesin (sızıntı).
- Veriden öğrenilen işlemler (imputation, ölçekleme, özellik seçimi, PCA, SMOTE) **sadece train üzerinde fit** edilip teste uygulanır. Pipeline kullanılması önerilir.
- Müşteri bazında doldurma (aynı müşterinin diğer aylarının mod/medyanı) yapılırken train ve test grupları zaten ayrık olduğu için sızıntı olmaz; yine de grup içinde yapılmalı.
- Performans artmak zorunda değil; artma/azalma/değişmeme bilimsel olarak açıklanmalı.

## Ön işleme planı
1. "_" ve çöp karakterleri temizleyip sayısal tiplere çevirme.
2. Çöp kategorikleri NaN yapma ("_______", "_", "!@9#%8"); "NM" için karar verip gerekçelendirme.
3. Aykırı değer tespiti: IQR, Z-Score, kümeleme tabanlı (karşılaştırmalı). Geçersiz değerleri (negatif yaş vb.) NaN yapma.
4. Müşteri bazında tutarsızlık giderme ve eksik doldurma: Customer_ID içinde mod (kategorik/sabit alanlar), medyan (sayısal); kalan için genel medyan/mod. Alternatif olarak ortalama ve tahmin tabanlı (KNN/Iterative imputer) doldurma ile karşılaştırma.
5. Credit_History_Age → toplam ay; Type_of_Loan → kredi türü dummy'leri + kredi sayısı; Payment_Behaviour → iki ayrı kategorik özellik.
6. Encoding: Credit_Mix ve Payment_of_Min_Amount ordinal/label, Occupation one-hot.
7. Özellik üretme: borç/gelir oranı, EMI/maaş oranı, yatırım/maaş oranı vb.
8. Normalizasyon: Min-Max, Z-Score, Decimal Scaling karşılaştırması. **Ağaç modelleri ölçeğe duyarsızdır**; GB sonucunun değişmemesi beklenir ve sunumda bu açıklanır.
9. Ayrıklaştırma: Age ve gelir için equal-width vs equal-frequency binning, bin means/median smoothing, concept hierarchy (yaş grubu).
10. İndirgeme ve özellik seçimi: ID/Name/SSN kaldırma, korelasyon tabanlı fazlalık, feature importance / forward-backward seçim, PCA (görselleştirme + deneme). Öncesi/sonrası boyut ve oran raporlanır.
11. Sınıf dengesizliği: class weight / sample_weight veya sadece train'de SMOTE (opsiyonel, ayrı ek deney).

## İstatistik ve görselleştirme
- **İstatistik:** Veri türleri; mean, weighted/trimmed mean, median, mode; varyans, std, MAD; çeyreklikler, IQR, beş sayı özeti; çarpıklık, normallik (Annual_Income çarpık → log dönüşüm); kovaryans/korelasyon matrisleri; ki-kare ve Cramér's V (Occupation, Credit_Mix, Payment_of_Min_Amount, Payment_Behaviour ↔ Credit_Score).
- **Temel grafikler:** Histogram, boxplot (aykırılar), Q-Q, quantile plot, scatter ve scatter matrix (sınıfa göre renkli), bar chart (sınıf dağılımı, meslek, eksik sayıları), heatmap (korelasyon, missingno).
- **İleri grafikler:** Parallel coordinates (sınıf profilleri), pixel-oriented (müşteri × ay eksik/tutarsızlık haritası), tree-map (meslek × skor), tag cloud (kredi türleri), Chernoff faces / star plot (sınıf ortalamaları), hierarchical / dimensional stacking, PCA 2D/3D projeksiyon.
- **Social network visualization uygun değil, yapılmayacak.**
- Her grafiğin altına ne gösterdiği ve yorumu yazılır.

## Benzerlik ve uzaklık
Örnek müşteri profilleri üzerinde Euclidean, Manhattan, Minkowski, Supremum karşılaştırması (ölçeklemeden önce/sonra); kredi türü dummy'leri üzerinde Jaccard, Hamming, simple matching, simetrik/asimetrik ikili benzerlik; cosine; Credit_Mix için sıralı veri uzaklığı; karma özelliklerde Gower; benzerlik/uzaklık matrisi heatmap'leri.

## Ek deneyler (not artırır)
Adım adım ablation: Orijinal → +temizleme → +imputation → +özellik üretimi → +encoding → +özellik seçimi → +dengesizlik çözümü. Ayrıca imputation yöntemleri karşılaştırması, binning karşılaştırması, normalizasyonun etkisini göstermek için opsiyonel KNN karşılaştırması.

## Hoca sorularına hazır cevaplar
- **Neden Gradient Boosting:** Karma türde tablo veri, doğrusal olmayan ilişkiler ve etkileşimler; ardışık ağaçlar önceki hataları (residual) düzeltir; aykırılara görece dayanıklı; feature importance verir.
- **Neden diğerleri değil:** Logistic Regression doğrusal; KNN/SVM ölçeğe duyarlı ve 100K satırda yavaş; Naive Bayes bağımsızlık varsayar (gelir, borç, EMI ilişkili); Random Forest ağaçları bağımsız kurar, GB sıralı hata düzeltir.
- **XGBoost farkı:** XGBoost L1/L2 regularization, ikinci türev, NaN'ı kendisi işleme ve paralel çalışma ekler. Klasik GB, boosting mantığını en saf haliyle ve ön işlemenin etkisini net görmek için seçildi.
- **Normalizasyon neden etkilemedi:** Ağaç bölünmeleri değer sırasına dayanır; monoton dönüşümler sırayı değiştirmez.
- **Parametreler:** n_estimators (ağaç sayısı), learning_rate (her ağacın katkısı), max_depth (ağaç derinliği), subsample (örnek oranı).

## Teslim edilecekler
Sunum (PPTX veya eşdeğeri), orijinal veri + link, ön işlenmiş veri, eksiksiz kod + `requirements.txt`, istatistik çıktıları, görseller, model sonuçları, karşılaştırma tabloları/grafikleri, kısa README, veri kalitesi karşılaştırma tablosu (kayıt, özellik, eksik, tekrar, aykırı sayısı, boyut: öncesi/sonrası ve hangi yöntemle değiştiği), sunumda üyelerin katkıları.

## Sunum bölümleri
1 Başlık · 2 Problem ve amaç · 3 Veri kaynağı ve özellikleri · 4 Veri problemleri · 5 İstatistik · 6 Görselleştirme · 7 Benzerlik/uzaklık · 8 Problem ve algoritma · 9 Deney I · 10 Ön işleme yöntemleri · 11 Her yöntemin etkisi · 12 Deney II · 13 Karşılaştırma · 14 Ek deneyler · 15 Kodun önemli bölümleri · 16 Sonuç · 17 Kaynakça

## Değerlendirme (100)
Veri seti 10 · İstatistik 10 · Görselleştirme 10 · Benzerlik 10 · **Ön işleme 30** · Model/deneyler 10 · Sunum 10 · Kod hâkimiyeti 10. Uygunsuz yöntemi sadece sayı artırmak için eklemek puan getirmez.

## Kod kuralları
- Python, pandas, numpy, matplotlib/seaborn, scipy, scikit-learn, missingno, (opsiyonel) imbalanced-learn, gower, wordcloud, squarify.
- Notebook'lar: `01_eda`, `02_deney1_baseline`, `03_preprocessing`, `04_deney2`, `05_ek_deneyler`.
- Kod basit ve okunabilir; her hücrede kısa Türkçe açıklama. Öğrenciler sınıfta kodu açıklayıp küçük değişiklik yapabilmeli.
- `pd.read_csv("train.csv", low_memory=False)`; karışık tipli kolonlar önce string olarak ele alınıp temizlenir.
- Sabit seed; ayrım GroupShuffleSplit ile Customer_ID'ye göre.
