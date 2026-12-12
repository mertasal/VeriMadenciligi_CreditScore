# Konuşma metni: Credit Score sınıflandırma sunumu

Toplam süre yaklaşık **20 dakika** (26 slayt). Soru-cevap bu süreye dahil değil. Konuşma hızı dakikada yaklaşık 125 kelime olacak şekilde yazıldı. Sesli okununca kendi cümlelerinizle söylemeniz daha doğal olur; sayıları ise slayttaki gibi söyleyin.

**Önerilen paylaşım** (değiştirebilirsiniz):
- [Üye 1]: slayt 1–12 (problem, veri görselleştirme, Deney I, temizleme), yaklaşık 9,8 dk.
- [Üye 2]: slayt 13–26 (gürültü, doldurma, özellik seçimi, sonuçlar, kapanış), yaklaşık 10,2 dk.

Her slaytın başlığında o slaytın süresi ve sunumun o slayt bitene kadarki toplam süresi yazıyor. Aynı metin PPTX dosyasında konuşmacı notu olarak da var.

---

## 1 · Kapak (0:20 · toplam 0:20)

Merhaba, ben [Üye 1], bu da [Üye 2]. Veri Madenciliği projemizde Kaggle'daki Credit Score veri setiyle müşterilerin kredi skorunu tahmin ettik. Sorumuz şu: aynı Gradient Boosting modeline önce neredeyse ham veriyi, sonra ön işlenmiş veriyi verirsek ne değişir? Sunumun yarısı ön işleme üzerine.

## 2 · Problem ve veri (0:50 · toplam 1:10)

Veri setinde 100 bin satır ve 28 kolon var. Ama bunlar aslında 12.500 müşterinin Ocak'tan Ağustos'a 8 aylık kayıtları. Bu panel yapı hem sorunların hem de çözümün anahtarı oldu.

Hedef kolon Credit_Score; üç sınıf var: Good, Standard ve Poor. Sınıflar dengesiz: yarısından fazlası Standard, Good sadece yüzde 18. Bu yüzden ana ölçümüz accuracy değil, macro F1. Macro F1 her sınıfın F1 skorunu ayrı hesaplayıp eşit ağırlıkla ortalıyor; böylece az olan Good da Standard kadar önemli sayılıyor. Herkese Standard diyen bir model yüzde 53 accuracy alır, ama tek bir Good müşteriyi bile bulamaz.

Model olarak scikit-learn'ün GradientBoostingClassifier'ını kullandık: hataları adım adım düzelten küçük karar ağaçları.

## 3 · Ham verideki sorunlar (0:50 · toplam 2:00)

Ham veride dört tür sorun bulduk. 60 bin açık eksik hücre var. 53 bin gizli eksik var: hücre dolu görünüyor ama içinde alt çizgi, anlamsız semboller ya da "NM" gibi değerler var. Yaklaşık 20 bin gürültülü değer var: yaşı 4510 olan satırlar, eksi 100 kredi sayısı gibi. Ve 8 sayısal kolon, sonlarındaki alt çizgi yüzünden metin olarak okunmuş.

Asıl gözlemimiz şu: her müşterinin 8 ayı var ve yaş, gelir, kart sayısı gibi değerler aylar boyunca aynı kalıyor. Yani bozuk bir değerin doğrusu çoğu zaman aynı müşterinin diğer aylarında yazıyor. Bu yüzden satır silmek yerine düzeltmeyi seçtik; projede hiç satır silmedik.

## 4 · Görselleştirme: eksik değerler (1:00 · toplam 3:00)

Ön işlemeye geçmeden önce veriyi görselleştirerek tanıdık. Bu grafik her kolondaki eksikleri gösteriyor. Mavi kısım açık boş hücreler; pandas'ın isna fonksiyonu bunları görüyor. Turuncu kısım ise dolu görünen çöp değerler: Credit_Mix'te tek bir alt çizgi, Payment_Behaviour'da "!@9#%8" gibi bir sembol dizisi, meslekte yedi alt çizgi. Bunları ayrıca saymasaydık en çok eksik olan kolonu, yani Credit_Mix'i hiç fark etmeyecektik.

İkinci soru: eksikler rastgele mi? İki kolonun birlikte eksik olma korelasyonu en fazla 0,034; yani eksikler birbirinden bağımsız. Credit_Mix'i eksik olan satırların sınıf dağılımı da genel dağılımla neredeyse aynı: yüzde 29, 53 ve 18. Yani eksiklik sınıf hakkında bilgi taşımıyor. Type_of_Loan dışındaki her eksik satırın müşterisinin en az bir dolu ayı var. Doldurmayı bu yüzden müşterinin kendi aylarından yaptık.

## 5 · Görselleştirme: dağılımlar (0:55 · toplam 3:55)

Histogramlar gürültünün boyutunu gösteriyor. Üst satır ham veri: dört kolonun neredeyse bütün değerleri tek bir çubuğa sıkışmış, çünkü eksen 8.698 yaşa, 24 milyon gelire ve yüzde 5.797 faize kadar uzuyor. Yani ham histogram sadece gürültünün varlığını gösteriyor. Alt satırda aynı kolonların IQR sınırları içindeki değerleri var; gerçek şekil burada görünüyor. Bu sadece bir görünüm, veriden satır silinmedi.

Yıllık gelirin çarpıklığı 12,5. Log dönüşümü bunu 1,8'e indiriyor ama simetrik yapmıyor; IQR içindeki veride log alınca eksi 0,11, yani neredeyse simetrik. Sıra önemli: önce gürültü temizliği, sonra dönüşüm. Bir de faiz ve hesap sayısındaki düz basamaklara dikkat: değerler belli aralıklarda eşit olasılıkla üretilmiş gibi duruyor. Veri büyük ihtimalle yapay üretilmiş.

## 6 · Görselleştirme: korelasyon (1:00 · toplam 4:55)

Solda Pearson, sağda Spearman korelasyonu; ikisi de ham veride. Pearson değerin kendisine bakar, Spearman ise sırasına. Soldaki gri satırlar gürültülü kolonlar: Pearson orada sıfır. Sağda aynı kolonlar arasında 0,3 ile 0,6 arası ilişkiler görünüyor.

En çarpıcı örnek yıllık gelir ile aylık maaş: Pearson 0,031, Spearman 0,975. Bu iki kolon aslında aynı bilgi; birkaç milyonluk sahte gelir doğrusal ilişkiyi tamamen bozuyor. Faiz ile sınıf arasında da Pearson eksi 0,003, Spearman eksi 0,46. Yani gürültü önemli ilişkileri gizliyor.

Kategorik kolonlar için Cramér's V kullandık: Credit_Mix 0,40 ve asgari ödeme 0,31 ile güçlü; meslek ve ay 0,03, yani ihmal edilebilir. 100 bin satırda ki-kare testi her şeyi anlamlı buluyor; bu yüzden ilişkinin gücünü V ile okuduk.

## 7 · Görselleştirme: sınıflar nerede ayrışıyor? (0:55 · toplam 5:50)

Gürültüsüz kolonlarda sınıfları üst üste çizdik: turuncu Poor, mavi Standard, yeşil Good. Sağ üstteki borç grafiğinde 1.500 civarında keskin bir eşik var. Borcu 1.500'ün üstünde olanların oranı Good'da yüzde 2,6, Standard'da 22,4, Poor'da 66,7. Kredi geçmişinde de benzer bir ayrım var: 180 aydan kısa geçmiş Good'da yüzde 4,2, Poor'da yüzde 52,7. Kredi kullanım oranında ise üç eğri üst üste; bu kolon sınıfları ayırmıyor.

Keskin eşikler, karar ağacının sorduğu soruyla aynı: borç 1.500'den küçük mü? Scatter matrix'te de eksenlere paralel dikdörtgen bloklar gördük. Gradient Boosting'i seçmemizin veriden gelen gerekçesi bu.

## 8 · Görselleştirme: çok boyutlu grafikler (1:05 · toplam 6:55)

İleri görselleştirme yöntemlerinden dördü. Sol üstte paralel koordinatlar: kalın çizgiler sınıfların medyan profili. Risk eksenlerinde sıra hep Poor, Standard, Good; gelir, bakiye ve kredi geçmişinde tersine dönüyor. İnce çizgiler ise çok karışık: sınıflar ortalamada ayrışıyor ama tek tek kayıtlarda örtüşüyor.

Sağ üstte dimensional stacking: dört özellik tek ızgarada. Boş hücreler tesadüf değil: Credit_Mix'i Bad olan hiçbir kayıtta asgari ödeme "No" değil, Good olan hiçbir kayıtta "Yes" değil. Bunlar istisnasız kurallar; yapay verinin bir işareti daha.

Sol altta tree-map: her meslek kutusunda sınıf oranları aynı, yani meslek skoru belirlemiyor. Sağ altta PCA: ham veride iki bileşen varyansın yüzde 25,4'ünü açıklıyor, değerler yüzdelik sıraya çevrilince yüzde 49,3'ünü. Gürültü varken PCA da anlamlı bir indirgeme yapamıyor. Star plot ve Chernoff yüzleri de notebook'ta; aynı sıralamayı gösteriyorlar. Bu bulgularla deney düzenine geçelim.

## 9 · Deney düzeni (0:45 · toplam 7:40)

Ödevin kuralı iki deney: aynı model, aynı parametreler, aynı test satırları. Değişen tek şey veri olmalı. Deney I'de sadece modelin çalışması için zorunlu işlemleri yaptık; Deney II'de tam ön işleme uyguladık.

Adil karşılaştırma için ayrım fonksiyonu ve model parametreleri tek bir dosyada, src/ortak.py'de duruyor; iki notebook da oradan çağırıyor. Ayrımı satıra göre değil müşteriye göre yaptık: GroupShuffleSplit aynı müşterinin 8 ayını ya tamamen train'e ya tamamen test'e koyuyor. Bunu yapmasaydık model test müşterisini train'deki aylarından ezberlerdi ve sonuç olduğundan iyi görünürdü. Test kümesi 2.500 müşteri, 20 bin satır.

## 10 · Deney I (0:40 · toplam 8:20)

Deney I'in sonuçları: accuracy 0,700, yani test satırlarının yüzde 70'i doğru sınıfta. Macro F1 0,677. ROC-AUC 0,852; bu, modelin olasılıkları ne kadar doğru sıraladığını gösteriyor: 0,5 yazı-tura, 1 kusursuz.

En zayıf sınıf Good: F1 0,602 ve Good müşterilerin 1.360'ı Standard sanılmış. Train ve test skorları çok yakın, yani model ezberlemiyor; sorun veride. Örneğin çöp değerler kendi kodunu aldı ve model alt çizgiyi gerçek bir kategori gibi kullandı.

## 11 · Ön işleme akışı (0:40 · toplam 9:00)

Ön işlemeyi altı adımda yaptık: temizleme, gürültü tespiti, müşteri içi doldurma, metinden özellik çıkarma, encoding ve oranlar, son olarak özellik seçimi. En çok değer değiştiren adım üçüncüsü: 123 bin değer dolduruldu.

Normalizasyon, ayrıklaştırma ve PCA'yı da denedik ve ölçtük, ama fayda görmediğimiz için Deney II'ye eklemedik. Her değişikliği bir kayıt tablosuna yazdık: toplam 60 işlem; hangi kolonda, kaç değerin, hangi yöntemle ve neden değiştiği belli.

## 12 · Adım 1: Temizleme (0:45 · toplam 9:45)

İlk adımda sıra önemli. Önce çöp değerleri işaretleyip NaN yaptık, yani "bilinmiyor" dedik. Sonra kalan değerlerin başındaki ve sonundaki alt çizgiyi silip sayıya çevirdik; kodu tek satır.

Sıra neden önemli? Amount_invested_monthly kolonundaki "__10000__" aslında bir yer tutucu. Deney I önce alt çizgiyi sildiği için bu değer 4.305 satıra gerçek bir 10000 olarak girdi. Biz önce çöpü işaretlediğimiz için bu hata olmadı. Toplam 53 bin gizli eksik NaN yapıldı; doğru değerleri üçüncü adımda aynı müşteriden geliyor.

## 13 · Adım 2: Gürültü (1:00 · toplam 10:45)

Gürültüyü bulmak için üç klasik yöntemi denedik ve her biri bir yerde yanıldı. Önce iki terim: precision, işaretlediklerimizin kaçının gerçekten gürültü olduğu; recall, gerçek gürültünün kaçını bulduğumuz.

Z-Score ortalama ve standart sapmayı kullanıyor. Ama eksi 100 gibi değerler standart sapmayı 62,8'e şişirdi; eksi 100'ün z-skoru sadece eksi 1,64 çıktı ve yakalanmadı. Num_of_Loan'da recall 0,094. IQR ise tersini yaptı: geliri yüksek olan gerçek müşterileri gürültü sandı. İşaretlediği 2.799 gelirin 1.800'ü kişinin her ayında aynı olan gerçek gelir; precision 0,357.

Bizim kuralımız iki şartı birlikte istiyor: değer IQR sınırlarının dışında olacak ve hiçbir müşterinin tipik değerine yakın olmayacak. Bu kural, kontrol ettiğimiz altı kolonun hepsinde precision ve recall 1 verdi, çünkü bu verideki gürültü gerçek değerlerden çok uzak. Toplam 19.928 değer silinmedi, NaN yapıldı.

## 14 · Adım 3: Müşteri içi doldurma (1:00 · toplam 11:45)

Bu, sunumun en önemli adımı; birazdan göreceğimiz gibi kazancın tamamı buradan geliyor. Eksik bir değeri genel ortalamayla değil, aynı müşterinin diğer aylarıyla dolduruyoruz: ya müşterinin medyanıyla ya da önceki ve sonraki ay arasındaki ara değerle.

Her kolon için hangisinin kullanılacağını ölçerek seçtik: bilinen değerlerin yüzde 10'unu gizledik, her yöntemle tahmin ettik ve hatası en küçük olanı seçtik. Kategoriler için aynı fikir: müşterinin en sık değeri ya da komşu ay.

Kredi geçmişi özel bir durum: her ay tam 1 ay artıyor, o yüzden eksik ay hatasız hesaplanıyor; komşu aylarla hata 0,358 ay olurdu. Type_of_Loan boşsa müşterinin kredisi yok demek; onu "No Loan" yaptık. Toplam 123 bin değer dolduruldu.

## 15 · Adım 4–5: Özellik üretimi ve encoding (0:45 · toplam 12:30)

Bazı kolonlarda bilgi metnin içine gömülüydü. Kredi geçmişi "22 Years and 1 Months" gibi yazılmış; bunu 265 aya çevirdik. Type_of_Loan'da 6.261 farklı metin vardı; bunları 9 kredi türünün sayısına çevirdik ve toplamın kredi sayısına eşit olduğunu kontrol ettik. Payment_Behaviour iki bilgiyi birleştiriyordu, harcama düzeyi ve ödeme büyüklüğü; ikiye ayırdık.

Ay isimleri Deney I'de alfabetik kodlanmıştı, Nisan sıfır oluyordu; zaman sırasına çevirdik. Credit_Mix sıralı olduğu için 0-1-2, meslek sırasız olduğu için one-hot. Ayrıca borç/gelir gibi dört oran ürettik.

## 16 · Benzerlik, uzaklık ve normalizasyon (0:45 · toplam 13:15)

Ölçeklemeden Euclidean uzaklık hesaplanınca uzaklığın yüzde 99,2'si yıllık gelirden geliyor; diğer kolonlar neredeyse hiç sayılmıyor. Z-Score sonrası hiçbir özellik yüzde 15'ten fazla pay almıyor.

Uzaklığın işe yarayıp yaramadığını şöyle ölçtük: bir müşterinin en yakın komşusu aynı sınıftan mı? Rastgele seçimde 0,387, ham Euclidean'da 0,452, Z-Score sonrası 0,522; denediğimiz dokuz ölçünün en iyisi.

Ama Gradient Boosting için normalizasyonun etkisi sıfır: tahminlerin yüzde 100'ü aynı kaldı, çünkü ağaç değerleri eşikle bölüyor ve sıralama değişmiyor. Uzaklık kullanan KNN'de ise macro F1 yaklaşık 0,11 arttı.

## 17 · Adım 6: İndirgeme ve özellik seçimi (0:40 · toplam 13:55)

Ön işlemeden sonra 50 sayısal özellik vardı. Önce birbirinin kopyası olanı çıkardık: aylık maaş yıllık gelirle 0,975 korelasyonlu. Kalan 49 özellikten önem sırasına göre 12 tane seçtik. Doğrulama F1'i 0,6856'dan 0,6860'a geçti; bu fark dalgalanmadan küçük, o yüzden "iyileşti" değil "kayıp yok" diyoruz.

PCA varyansın yüzde 95'ini tutsa da F1'i 0,627'ye düşürdü, uygulamadık. Bu kararları test kümesine hiç bakmadan, train içinden ayırdığımız doğrulama kümesiyle verdik. Bonus olarak eğitim süresi 104 saniyeden 31 saniyeye indi.

## 18 · Veri kalitesi: önce ve sonra (0:30 · toplam 14:25)

Ön işlemenin özeti bu tablo. Satır sayısı 100 bin olarak kaldı. Açık eksik, gizli eksik, gürültü ve metin olarak okunan sayısal kolonlar sıfırlandı. Referans gürültü satırı bağımsız bir kontrol: müşterinin sabit kalması gereken bir değerin kendi modundan sapması; önce 13.748 hücre vardı, şimdi sıfır. Kolon sayısı 54'e çıktı ama modele 12 özellik giriyor. Önce bu temizliğin verideki ilişkileri nasıl değiştirdiğine grafiklerle bakalım.

## 19 · Görselleştirme: temizlikten sonra (0:45 · toplam 15:10)

Temizlikten sonra aynı analizleri tekrarladık. Solda her kolonun sınıfla korelasyonu: gri nokta önce, mavi nokta sonra. Gürültülü sekiz kolonda Pearson önce sıfırdı, şimdi 0,16 ile 0,48 arasında; faizde eksi 0,006'dan eksi 0,484'e. Sağ üstte gelir ve maaş: Pearson 0,031'den 0,998'e çıktı. Sağ altta faiz: en büyük değer 5.797'den 34'e indi. Doğal kolonlarda IQR dışı oran aynı kaldı; gerçek uç değerlere dokunmadık. Şimdi asıl soru: bu temizlik modeli ne kadar iyileştirdi?

## 20 · Deney II (0:50 · toplam 16:00)

Model, parametreler ve test satırları aynı; sadece veri farklı. Her metrik arttı. Accuracy 0,013 arttı: aynı 20 bin test satırında 262 doğru tahmin daha demek. Balanced accuracy, yani sınıfların recall ortalaması, 0,031 arttı. Ana ölçümüz macro F1, 0,677'den 0,698'e çıktı.

En büyük kazanç en zayıf sınıfta: Good F1 0,050 arttı ve Good müşterilerin yüzde 62'si yerine yüzde 71'i bulunuyor. Bedelini de söyleyelim: Standard sınıfı 180 doğru tahmin kaybetti. Üstelik model 23 yerine 12 özellikle ve üç kat hızlı eğitiliyor.

## 21 · Hatalar nerede azaldı? (0:45 · toplam 16:45)

Soldaki iki matris Deney I ve Deney II'nin confusion matrix'i, sağdaki ikisinin farkı: mavi artış, kahverengi azalış. En büyük değişim Good satırında: Standard sanılan Good müşteri 1.360'tan 996'ya indi.

Satır bazında 932 tahmin düzeldi, 670 tahmin bozuldu; net 262. Bu net kazancın yüzde 60'ı, ham veride Credit_Mix'i alt çizgi olan satırlardan geliyor. Bu satırlar test kümesinin sadece yüzde 20'si ve accuracy'leri 0,673'ten 0,713'e çıktı. Yani model en çok, müşterinin diğer aylarından doldurulan Credit_Mix sayesinde kazandı.

## 22 · Fark şans mı? (0:50 · toplam 17:35)

0,021 küçük bir fark; şans olabilir mi? Üç yolla test ettik. Birincisi bootstrap: test müşterilerini bin kez yeniden örnekledik ve her seferinde farkı hesapladık. Satırları değil müşterileri örnekledik, çünkü aynı müşterinin ayları birbirine bağlı. Farkların yüzde 95'i 0,014 ile 0,029 arasında; bin örneğin hiçbirinde fark sıfır ya da negatif değil. Aralık sıfırı içermediği için fark anlamlı.

İkincisi, müşteri ayrımını beş farklı şekilde yaptık; fark beşinde de pozitif. Üçüncüsü McNemar testi: p-değeri çok küçük, ama bu test aynı müşterinin 8 ayını bağımsız saydığı için iyimser; onu sadece destek olarak veriyoruz.

## 23 · Hangi adım işe yaradı? Ablation (0:50 · toplam 18:25)

Farkı hangi adım yarattı? Ablation şu demek: Deney I'den başlayıp ön işleme adımlarını tek tek ekledik ve her adımın katkısını ölçtük. Grafikteki her nokta bir model, dikey çubuk o adımın güven aralığı.

Tek büyük sıçrama doldurma adımında: artı 0,021, yani iki deney arasındaki farkın tamamı. Temizleme tek başına anlamsız: çöpü NaN yapmak yetmiyor, yerine doğru değeri koymak gerekiyor. Özellik üretimi, encoding ve seçim F1'i değiştirmedi; ama seçim modeli 50'den 12 özelliğe indirip üç kat hızlandırdı. Sağdaki grafikte en çok kazanan sınıfın Good olduğu görülüyor.

## 24 · Ek deneyler (0:50 · toplam 19:15)

Kararlarımızı alternatiflerle de karşılaştırdık. Doldurmada müşteri bazlı yöntemler en iyisi; genel medyan F1'i 0,019 düşürdü, IterativeImputer ise 107 imkânsız negatif değer üretti. Binning hiçbir durumda iyileştirmedi; az kutulu, denetimsiz binning anlamlı olarak kötüleştirdi. Normalizasyon Gradient Boosting'i hiç değiştirmedi, KNN'yi çok iyileştirdi.

Sınıf ağırlığı ve SMOTE ilginç: Good ve Poor'u daha çok buluyor ama Standard'ı kaybediyor; macro F1 ve AUC aynı kalıyor. Yani model daha iyi olmuyor, sadece karar sınırı kayıyor. Toplam 24 karşılaştırmanın 9'u anlamlı; anlamsız sonuçları da raporladık.

## 25 · Sonuç (0:30 · toplam 19:45)

Tek cümleyle: bu veride ön işlemenin işe yarayan kısmı, kirli değerleri bulup aynı müşterinin diğer aylarından düzeltmek oldu. Gradient Boosting bunu kendi başına yapamıyor. Hiç satır silmeden eksik, çöp ve gürültülü değerleri düzelttik ve macro F1 her ayrımda arttı. Ölçek ve kodlama gibi biçim değişiklikleri ise ağaç modelini etkilemedi.

## 26 · Katkılar ve kaynaklar (0:15 · toplam 20:00)

Katkılarımız slaytta yazıyor: [kısa özet]. Kodun tamamı notebook'larda ve sunumdaki bütün sayılar notebook çıktılarından. Dinlediğiniz için teşekkürler; sorularınızı alabiliriz.

---

# Olası sorular ve kısa cevaplar

**Neden hiç satır silmediniz?**
Bozuk değerin doğrusu çoğu zaman aynı müşterinin diğer aylarında vardı. Satır silmek hem bilgi kaybı olurdu hem de iki deneyin test satırlarını farklılaştırırdı.

**Neden accuracy değil macro F1?**
Sınıflar dengesiz (Standard %53, Good %18). Macro F1 her sınıfı eşit saydığı için Good'daki başarıyı da gösteriyor.

**Gürültü kuralı precision ve recall 1 verdi; bu bir hata değil mi?**
Kontrol ettik, hata değil. Bu veride gürültü gerçek değerlerden çok uzak (yaş 4510 gibi), o yüzden ayrılabiliyor. "Kuralımız kusursuz" değil, "bu veride gürültü ayrılabilir" diyoruz. Kuralın asıl kazancı, IQR'ın gürültü sandığı gerçek yüksek gelirleri korumak.

**Normalizasyonu neden uygulamadınız?**
Gradient Boosting'de Min-Max, Z-Score ve Decimal Scaling tahminleri hiç değiştirmedi (%100 aynı). Ağaç değerleri eşikle böldüğü için sıralama korunuyor. Uzaklık kullanan KNN'de ise büyük fark yaptı (+0,11).

**Kararları test kümesine bakarak mı verdiniz?**
Hayır. Özellik seçimi ve yöntem seçimleri train içinden, yine müşteriye göre ayrılmış bir doğrulama kümesiyle yapıldı. Bir sınır olarak şunu söyleyebiliriz: 03'teki kararlar seed 42 ayrımının train kısmında verildi ve diğer ayrımlarda sabit tutuldu.

**McNemar p-değeri neden "iyimser"?**
McNemar her satırı bağımsız sayıyor, ama aynı müşterinin 8 ayı birbirine bağlı. Bu yüzden asıl kanıt olarak müşteri bazlı bootstrap'i ve 5 farklı ayrımı kullandık.

**SMOTE neden Deney II'de yok?**
Ek deneyde denedik. Good ve Poor recall'unu artırdı ama Standard recall'unu düşürdü; macro F1 ve AUC değişmedi. Yani modele yeni bilgi katmadı, sadece karar sınırını kaydırdı.

**Veri yapay görünüyor; bu sonuçları etkiler mi?**
Histogramdaki düz basamaklar, scatter matrix'teki dikdörtgen bloklar ve dimensional stacking'deki istisnasız kurallar verinin büyük ihtimalle yapay üretildiğini gösteriyor. Bu, gürültünün gerçek değerlerden kolay ayrılmasını ve ağaç modelinin güçlü olmasını açıklıyor. Yöntemimiz (müşteri içi düzeltme) genel bir fikir, ama elde ettiğimiz sayıları gerçek banka verisine doğrudan genellemiyoruz.
