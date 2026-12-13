# Konuşma metni: Credit Score sınıflandırma sunumu

Toplam süre yaklaşık **28 dk 00 sn** (27 slayt). Bu, 20 dakikayı yaklaşık 8 dk 0 sn aşıyor; gerekirse 12–16 ve 22–23. slaytlardaki örnekler kısaltılabilir. Soru-cevap bu süreye dahil değil. Konuşma hızı dakikada yaklaşık 125 kelime olacak şekilde yazıldı. Sesli okununca kendi cümlelerinizle söylemeniz daha doğal olur; sayıları ise slayttaki gibi söyleyin.

**Önerilen paylaşım** (değiştirebilirsiniz):
- [Üye 1]: slayt 1–11 (problem, veri görselleştirme, Deney I, temizleme, gürültü, doldurma), yaklaşık 9,8 dk.
- [Üye 2]: slayt 12–27 (özellik üretimi ve seçimi, sonuçlar, özellik önemi, kapanış), yaklaşık 18,2 dk.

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

## 4 · Görselleştirme: eksik değerler (1:15 · toplam 3:15)

Önce veriyi grafiklerle tanıdık. Bu grafik her kolonda kaç eksik değer olduğunu gösteriyor. Mavi kısım gerçekten boş olan hücreler; pandas bunları kendiliğinden bulur. Turuncu kısım ise dolu görünen ama anlamsız değerler: tek bir alt çizgi ya da "!@9#%8" gibi semboller. Bunlara gizli eksik diyoruz.

En çok eksik olan kolon Credit_Mix: satırların yüzde 20'si. Ama hepsi turuncu, yani gizli. Sadece boş hücreleri sayan biri en çok eksik olan kolonu hiç fark etmezdi. Oysa Credit_Mix modelin en önemli özelliklerinden biri çıktı.

Bu eksikler rastgele dağılmış; sınıfla bir ilişkileri yok. Ayrıca Type_of_Loan dışında her eksik satırın müşterisinin başka bir ayında değer var. Bu yüzden eksikleri silmek yerine müşterinin kendi aylarından doldurduk.

## 5 · Görselleştirme: histogram (1:15 · toplam 4:30)

İkinci grafik histogram: dört kolonun değer dağılımı. Histogram, değerleri aralıklara bölüp her aralıkta kaç satır olduğunu sayar.

Üst satır ham veri. Dört kolonda da değerlerin neredeyse hepsi tek bir çubuğa sıkışmış. Sebebi eksen: birkaç bin bozuk değer yüzünden yaş ekseni 8.698'e, faiz yüzde 5.797'ye kadar uzuyor. Yani ham grafik bize sadece "burada gürültü var" diyor, dağılımı göstermiyor.

Alt satırda aynı kolonların makul aralıktaki değerlerini çizdik ve gerçek şekil ortaya çıktı. Bu sadece bir görünüm; hiçbir satırı silmedik.

Bir de düz basamaklara dikkat edin: faiz ve hesap sayısı belli aralıklarda neredeyse eşit sıklıkta. Doğal veride bu pek görülmez; veri büyük ihtimalle yapay üretilmiş. Bu da gürültünün gerçek değerlerden neden bu kadar kolay ayrıldığını açıklıyor.

## 6 · Deney düzeni (0:45 · toplam 5:15)

Ödevin kuralı iki deney: aynı model, aynı parametreler, aynı test satırları. Değişen tek şey veri olmalı. Deney I'de sadece modelin çalışması için zorunlu işlemleri yaptık; Deney II'de tam ön işleme uyguladık.

Adil karşılaştırma için ayrım fonksiyonu ve model parametreleri tek bir dosyada, src/ortak.py'de duruyor; iki notebook da oradan çağırıyor. Ayrımı satıra göre değil müşteriye göre yaptık: GroupShuffleSplit aynı müşterinin 8 ayını ya tamamen train'e ya tamamen test'e koyuyor. Bunu yapmasaydık model test müşterisini train'deki aylarından ezberlerdi ve sonuç olduğundan iyi görünürdü. Test kümesi 2.500 müşteri, 20 bin satır.

## 7 · Deney I (0:40 · toplam 5:55)

Deney I'in sonuçları: accuracy 0,700, yani test satırlarının yüzde 70'i doğru sınıfta. Macro F1 0,677. ROC-AUC 0,852; bu, modelin olasılıkları ne kadar doğru sıraladığını gösteriyor: 0,5 yazı-tura, 1 kusursuz.

En zayıf sınıf Good: F1 0,602 ve Good müşterilerin 1.360'ı Standard sanılmış. Train ve test skorları çok yakın, yani model ezberlemiyor; sorun veride. Örneğin çöp değerler kendi kodunu aldı ve model alt çizgiyi gerçek bir kategori gibi kullandı.

## 8 · Ön işleme akışı (0:40 · toplam 6:35)

Ön işlemeyi altı adımda yaptık: temizleme, gürültü tespiti, müşteri içi doldurma, metinden özellik çıkarma, encoding ve oranlar, son olarak özellik seçimi. En çok değer değiştiren adım üçüncüsü: 123 bin değer dolduruldu.

Normalizasyon, ayrıklaştırma ve PCA'yı da denedik ve ölçtük, ama fayda görmediğimiz için Deney II'ye eklemedik. Her değişikliği bir kayıt tablosuna yazdık: toplam 60 işlem; hangi kolonda, kaç değerin, hangi yöntemle ve neden değiştiği belli.

## 9 · Adım 1: Temizleme (0:55 · toplam 7:30)

İlk adımda sıra önemli. Önce çöp değerleri işaretleyip NaN yaptık, yani "bilinmiyor" dedik. Sonra kalan değerlerin başındaki ve sonundaki alt çizgiyi silip sayıya çevirdik; kodu tek satır.

Sıra neden önemli? Amount_invested_monthly kolonundaki "__10000__" aslında bir yer tutucu. Bunu nereden biliyoruz? Bu değer 4.305 satırda harfi harfine aynı. Diğer yatırım değerlerinin ortancası 129, en büyüğü 1.977; yani 10000 en büyük gerçek değerin 5 katı. Biri boş alanlara "değer yok" yerine bunu yazmış. Deney I önce alt çizgiyi sildiği için bu değer 4.305 satıra gerçek bir 10000 olarak girdi. Biz önce çöpü işaretlediğimiz için bu hata olmadı. Toplam 53 bin gizli eksik NaN yapıldı; doğru değerleri üçüncü adımda aynı müşteriden geliyor.

## 10 · Adım 2: Gürültü (1:20 · toplam 8:50)

Gürültüyü bulmak için üç klasik yöntemi denedik ve her biri bir yerde yanıldı. Z-Score, tek başına IQR ve kümelemeyi sadece karşılaştırma için denedik; hiçbirini kullanmadık. Önce iki terim: precision, işaretlediklerimizin kaçının gerçekten gürültü olduğu; recall, gerçek gürültünün kaçını bulduğumuz.

Z-Score ortalama ve standart sapmayı kullanıyor. Ham veride kredi sayısı kolonunda 3.876 satırda eksi 100 yazıyor; kredi sayısı negatif olamaz, yani bu bir gürültü. Bu değerler standart sapmayı 62,8'e şişirdi; eksi 100'ün z-skoru sadece eksi 1,64 çıktı ve yakalanmadı. Num_of_Loan'da recall 0,094. IQR ise tersini yaptı: geliri yüksek olan gerçek müşterileri gürültü sandı. İşaretlediği 2.799 gelirin 1.800'ü kişinin her ayında aynı olan gerçek gelir; precision 0,357.

Kullandığımız kural IQR'ı bir müşteri şartıyla birleştiriyor ve iki şartı birlikte istiyor: değer IQR sınırlarının dışında olacak ve hiçbir müşterinin tipik değerine yakın olmayacak. Müşterinin tipik değeri, onun 8 aylık değerlerinin medyanı. Örneğin yaşı 4510 olan bir satır iki şartı da sağlıyor, yani gürültü. Ama çok yüksek bir gelir müşterinin her ayında aynıysa, o bir müşterinin tipik değeridir; kural onu korur. Bu kural, kontrol ettiğimiz altı kolonun hepsinde precision ve recall 1 verdi, çünkü bu verideki gürültü gerçek değerlerden çok uzak. Toplam 19.928 değer silinmedi, NaN yapıldı.

## 11 · Adım 3: Müşteri içi doldurma (1:00 · toplam 9:50)

Bu, sunumun en önemli adımı; birazdan göreceğimiz gibi kazancın tamamı buradan geliyor. Eksik bir değeri genel ortalamayla değil, aynı müşterinin diğer aylarıyla dolduruyoruz: ya müşterinin medyanıyla ya da önceki ve sonraki ay arasındaki ara değerle.

Her kolon için hangisinin kullanılacağını ölçerek seçtik: bilinen değerlerin yüzde 10'unu gizledik, her yöntemle tahmin ettik ve hatası en küçük olanı seçtik. Kategoriler için aynı fikir: müşterinin en sık değeri ya da komşu ay.

Kredi geçmişi özel bir durum: her ay tam 1 ay artıyor, o yüzden eksik ay hatasız hesaplanıyor; komşu aylarla hata 0,358 ay olurdu. Type_of_Loan boşsa müşterinin kredisi yok demek; onu "No Loan" yaptık. Toplam 123 bin değer dolduruldu.

## 12 · Adım 4–5: Özellik üretimi ve encoding, gerçek satır örneği (1:20 · toplam 11:10)

Bu adımı gerçek bir satırla anlatalım: veri setinin ilk satırı, CUS_0xd40 müşterisinin Ocak ayı. Kredi geçmişi "22 Years and 1 Months" diye metin olarak yazılmış. Model metni okuyamaz; Deney I'de bu kolon 404 ayrı kategoriydi ve 300 ayın 200 aydan uzun olduğunu bilmiyordu. Biz 22 çarpı 12 artı 1, yani 265 aya çevirdik.

Kredi türleri de tek bir metin; veride 6.261 farklı metin vardı. Her tür için bir sayı tuttuk: bu müşteride dört türden birer tane, diğer beşinden sıfır. Toplam dört, kredi sayısıyla aynı. Bir türden iki kredi varsa iki yazıyoruz; CUS_0xb217'de öğrenci kredisi iki kez geçiyor.

Ödeme davranışı iki bilgi taşıyor: harcama yüksek, ödemeler küçük. Bunu harcama 1, ödeme 0 diye ayırdık. Ocak, ay numarası 1 oldu; Deney I ayları alfabetik sıralamıştı, Nisan sıfırdı.

Credit_Mix bu satırda alt çizgiydi, yani çöp değer. Müşterinin diğer yedi ayı Good olduğu için Good yaptık; sıralı kodda Good 2. Meslekler arasında sıra olmadığı için one-hot kullandık. Son olarak oranlar: borç 809, yıllık gelir 19 bin, borç/gelir 0,042. Aynı borç düşük gelirde ağır, yüksek gelirde hafif; bunun gibi dört oran ürettik.

## 13 · Benzerlik ve uzaklık: iki gerçek müşteri (1:30 · toplam 12:40)

Uzaklığı iki gerçek müşteriyle gösterelim. A, CUS_0xb786, Poor sınıfında; B, CUS_0x1b9c, Good sınıfında. İkisinin de Ağustos satırını aldık. A'nın yıllık geliri yaklaşık 102 bin, B'ninki 11 bin 600; fark 90.351. Faizleri 3 ve 12, gecikmeleri 1 ve 24 gün.

Ölçeklemeden Euclidean uzaklık 90.682 çıkıyor. Sadece gelir farkı zaten 90.351; geri kalan 18 özellik uzaklığı yalnızca 330 kadar artırıyor. Yani faizdeki ve gecikmedeki fark neredeyse hiç sayılmıyor; bu uzaklık aslında gelir farkı. Altı örnek müşterinin bütün çiftlerinde de uzaklığın yüzde 99,2'si gelirden geliyor.

Z-Score ile her özelliği kendi standart sapmasına bölünce aynı iki müşterinin uzaklığı 7,7 oluyor ve hiçbir özellik yüzde 15,3'ten fazla pay almıyor. Cosine benzerliği ise uzaklık değil, iki müşterinin profilinin yönüne bakıyor. Formülü slaytta: iki müşterinin aynı özellikteki değerlerini çarpıp topluyoruz, sonra bunu iki vektörün uzunluklarının çarpımına bölüyoruz. Sonuç 1 ise aynı yön, 0 ise ilgisiz, eksi 1 ise zıt yön. Burada da aynı sorun var: ham veride bu iki müşteri 1,000, yani "aynı" çıkıyor, çünkü bütün vektörler gelir yönünü gösteriyor. Z-Score sonrası eksi 0,32; farklı yönlere sapıyorlar.

## 14 · Benzerlik ve uzaklık: veri türleri ve sonuç (1:45 · toplam 14:25)

Her veri türüne aynı ölçü uymuyor. Kredi türleri "var ya da yok" diye ikili bir veri. Aynı iki müşteriye bakalım: A'nın kredi oluşturma, borç birleştirme ve ihtiyaç kredisi var; B'nin konut kredisi ve belirtilmemiş bir kredisi var. Jaccard, ikisinde de olan türlerin sayısını, en az birinde olan türlerin sayısına bölüyor. Simple matching ise ikisinde de olan ve ikisinde de olmayan türleri toplayıp 9'a bölüyor. Ortak türleri yok, Jaccard 0. Simple matching ise 0,444 diyor, çünkü ikisinde de olmayan dört türü benzerlik sayıyor. Hiç kredisi olmayan iki müşteri simple matching'e göre tamamen aynı çıkıyor. Bu yüzden kredi türleri için Jaccard uygun.

Credit_Mix sıralı: Bad, Standard, Good. Her seviyeyi sırasına göre 0 ile 1 arasına yerleştirip iki değerin farkını alıyoruz. Sıralı uzaklık Bad ile Standard arasına 0,5, Bad ile Good arasına 1 veriyor; sırasız bir ölçü ikisine de 1 derdi. Sıra anlamlı, çünkü Poor oranı Bad'de 0,601, Good'da 0,160.

Hangi ölçünün işe yaradığını 3.000 müşteride ölçtük. Euclidean, farkların karelerinin toplamının karekökü; Z-Score ise her değerden ortalamayı çıkarıp standart sapmaya bölüyor. Soru şu: bir müşterinin en yakın komşusu aynı sınıftan mı? Rastgele seçimde 0,387, ham Euclidean'da 0,452, Z-Score sonrası 0,522; denediğimiz dokuz ölçünün en iyisi. Ama Gradient Boosting için normalizasyonun etkisi sıfır: tahminlerin yüzde 100'ü aynı kaldı, çünkü ağaç değerleri eşikle bölüyor ve sıralama değişmiyor. Uzaklık kullanan KNN'de ise macro F1 yaklaşık 0,11 arttı.

## 15 · Adım 6: Özellik seçimi, neyi attık (1:30 · toplam 15:55)

Ön işlemeden sonra 50 sayısal özellik vardı. Hepsine gerek var mı diye üç şeye baktık.

Birincisi, aynı bilgiyi taşıyan kolonlar. Yıllık gelir ile aylık maaş müşterileri neredeyse aynı sıraya diziyor; sıra korelasyonu 0,994, yani 1'e çok yakın. Örneğin geçen slayttaki A müşterisinin geliri 101.955, maaşı 8.544; B'nin geliri 11.604, maaşı 901. Geliri yüksek olanın maaşı da yüksek. Bu yüzden maaşı çıkardık; 49 aday kaldı.

İkincisi, korelasyonun göremediği fazlalık. Minimum ödeme kolonu sınıfla güçlü ilişkili, ama modelin ona verdiği önem 0,0001. Sebebi şu: Credit_Mix'i Bad olan 19.024 satırın hepsinde cevap Yes, Good olan 24.448 satırın hepsinde No. Yani bu bilgi Credit_Mix'te zaten var.

Üçüncüsü, modelin neredeyse hiç kullanmadığı gruplar. Özellik önemi, modelin ağaçlarda o özellikle yaptığı bölmelerin katkısı; bütün özelliklerin önemi toplanınca 1 ediyor. Borç tek başına 0,358 alırken 15 meslek kolonunun toplamı 0,0035, 9 kredi türü kolonunun toplamı 0,0086.

Sonunda 12 özellik kaldı. Slayt 12'deki müşterinin Ocak satırı modele artık bu 12 sayı olarak giriyor: borç 809,98, Credit_Mix 2, faiz 3 ve diğerleri.

## 16 · Adım 6: Özellik seçimi, kaç özellik yetiyor (2:00 · toplam 17:55)

Kaç özellik yettiğini şöyle bulduk: özellikleri önem sırasına dizdik ve ilk 5, 8, 10, 12 ve daha fazla özellikle modeli yeniden eğittik. Ölçü macro F1: üç sınıfın her biri için ayrı hesaplanan F1'in ortalaması; 1 kusursuz demek. 5 özellikle 0,6655, 10 ile 0,6817, 12 ile 0,6860. 12'den sonra eğri düz; 49 özelliğin hepsiyle 0,6856.

Bu küçük farklar anlamlı mı? Bunu görmek için aynı 49 özellikle modeli üç farklı rastgele örnekle eğittik. Skor 0,6856 ile 0,6902 arasında oynadı; yani sadece şans yüzünden 0,0046'lık fark çıkabiliyor. 12 ile 49 özellik arasındaki fark bundan çok küçük, bu yüzden "iyileşti" değil "kayıp yok" diyoruz. Kuralımız: 49 özellikle alınan en düşük skoru tutturan en küçük özellik sayısı; o da 12. Bu ölçümlerin hepsi train'in içinden müşteriye göre ayırdığımız doğrulama kümesinde yapıldı; test kümesine hiç bakmadık.

PCA'yı da denedik. PCA özellik seçmiyor, özellikleri karıştırıp yeni eksenler üretiyor. Varyansın yüzde 95'ini tutmak için 37 bileşen gerekti ve F1 0,6271'e düştü. Neden düştü? Ağaç her bölmede tek bir özelliğe bakıyor; örneğin "Credit_Mix Good mu?". Normalizasyon her kolonun sırasını koruduğu için ağacı değiştirmedi. PCA ise kolonları birbirine karıştırıyor; bu soru artık tek bir bölmeyle sorulamıyor. Ayrıca PCA sınıfa değil, verinin en çok değiştiği yöne bakıyor. Ayrıca bir bileşen Credit_Mix, kredi sayısı ve borcun karışımı; "borç 1.500'ü geçince" gibi yorumlanamıyor. Bu yüzden uygulamadık. Bonus olarak eğitim süresi 104 saniyeden 31 saniyeye indi.

## 17 · Veri kalitesi: önce ve sonra (0:30 · toplam 18:25)

Ön işlemenin özeti bu tablo. Satır sayısı 100 bin olarak kaldı. Açık eksik, gizli eksik, gürültü ve metin olarak okunan sayısal kolonlar sıfırlandı. Referans gürültü satırı bağımsız bir kontrol: müşterinin sabit kalması gereken bir değerin kendi modundan sapması; önce 13.748 hücre vardı, şimdi sıfır. Kolon sayısı 54'e çıktı ama modele 12 özellik giriyor. Önce temizliğin veriyi nasıl değiştirdiğine grafikle bakalım.

## 18 · Görselleştirme: temizlikten sonra (1:00 · toplam 19:25)

Faiz oranını temizlikten önce ve sonra, sınıflara göre çizdik. Bu bir boxplot: kutu değerlerin ortadaki yarısını, içindeki çizgi ortanca değeri gösteriyor.

Solda temizlikten önce. Kutuların üstünde binlere uzanan siyah noktalar var; bunlar sahte faiz değerleri, en büyüğü yüzde 5.797. Gerçek bir faiz oranı böyle olamaz.

Sağda temizlikten sonra. En büyük değer 34 ve sınıflar arasındaki fark net: Poor'un faizi en yüksek, Standard ortada, Good'unki en düşük. Yani temizlik sınıflar arasındaki farkı bozmadı, aksine görünür hale getirdi. Şimdi asıl soru: bu temizlik modeli ne kadar iyileştirdi?

## 19 · Deney II (0:50 · toplam 20:15)

Model, parametreler ve test satırları aynı; sadece veri farklı. Her metrik arttı. Accuracy 0,013 arttı: aynı 20 bin test satırında 262 doğru tahmin daha demek. Balanced accuracy, yani sınıfların recall ortalaması, 0,031 arttı. Ana ölçümüz macro F1, 0,677'den 0,698'e çıktı.

En büyük kazanç en zayıf sınıfta: Good F1 0,050 arttı ve Good müşterilerin yüzde 62'si yerine yüzde 71'i bulunuyor. Bedelini de söyleyelim: Standard sınıfı 180 doğru tahmin kaybetti. Üstelik model 23 yerine 12 özellikle ve üç kat hızlı eğitiliyor.

## 20 · Hatalar nerede azaldı? (0:45 · toplam 21:00)

Soldaki iki matris Deney I ve Deney II'nin confusion matrix'i, sağdaki ikisinin farkı: mavi artış, kahverengi azalış. En büyük değişim Good satırında: Standard sanılan Good müşteri 1.360'tan 996'ya indi.

Satır bazında 932 tahmin düzeldi, 670 tahmin bozuldu; net 262. Bu net kazancın yüzde 60'ı, ham veride Credit_Mix'i alt çizgi olan satırlardan geliyor. Bu satırlar test kümesinin sadece yüzde 20'si ve accuracy'leri 0,673'ten 0,713'e çıktı. Yani model en çok, müşterinin diğer aylarından doldurulan Credit_Mix sayesinde kazandı.

## 21 · Model en çok neye bakıyor? Özellik önemi (1:05 · toplam 22:05)

Peki model karar verirken en çok neye bakıyor? Bu grafik Deney II'deki 12 özelliğin önemini gösteriyor; hepsinin toplamı 1. Çubuk ne kadar uzunsa model o özelliği o kadar çok kullanmış demek.

İlk üç özellik, yani borç, Credit_Mix ve faiz oranı, önemin yüzde 78'ini taşıyor. Temizlik sonrası faiz grafiğinde de sınıfların faize göre net ayrıldığını görmüştük.

Credit_Mix ilginç: Deney I'de önemi 0,18'di, Deney II'de 0,29'a çıktı. Çünkü Deney I'de satırların beşte birinde Credit_Mix sadece bir alt çizgiydi. Müşterinin diğer aylarından doldurunca model bu özelliğe çok daha fazla güvenebildi. Bir önceki slaytta gördüğümüz kazancın kaynağı da buydu.

## 22 · Fark şans mı? Bootstrap (1:55 · toplam 24:00)

Deney II, macro F1'de 0,021 daha iyi. Ama bu küçük bir fark ve test kümemiz sonlu: 2.500 müşteri. Başka 2.500 müşteri seçseydik skorlar biraz farklı çıkardı. Ne kadar farklı? Deney I'in F1'i tek başına 0,663 ile 0,690 arasında oynuyor; bu oynama farkın kendisinden büyük. O zaman soru şu: 0,021 gerçek mi, yoksa test kümesinin şansı mı?

Bunu bootstrap ile cevapladık. Fikri basit: elimizdeki test kümesinden kura çekerek yeni test kümeleri üretiyoruz. Birinci adım: 2.500 test müşterisinden kurayla yine 2.500 müşteri çekiyoruz. Çektiğimiz müşteriyi geri koyuyoruz, yani aynı müşteri iki kez gelebilir, bazıları hiç gelmez. İkinci adım: çekilen müşterilerin bütün aylarında iki modelin F1'ini hesaplayıp farkı yazıyoruz. Modeli yeniden eğitmiyoruz; aynı tahminlere başka bir müşteri kümesiyle bakıyoruz. Üçüncü adım: bunu bin kez tekrarlıyoruz. Elimizde bin tane "başka bir test kümesi olsaydı fark ne olurdu" cevabı oluyor.

Grafik bu bin farkın dağılımı. Yüzde 95 aralığı şöyle bulunuyor: bin farkı küçükten büyüğe dizip en küçük 25'ini ve en büyük 25'ini atıyoruz. Kalan aralık artı 0,014 ile artı 0,029. Sıfır, yani "fark yok", bu aralığın içinde değil; bin örneğin hiçbirinde Deney I, Deney II'ye eşit ya da ondan iyi çıkmadı. Bu yüzden fark şans değil diyoruz.

Bir ayrıntı: satır değil müşteri çektik. Aynı müşterinin 8 ayı birbirine çok benziyor; satırları ayrı ayrı çekseydik elimizde 20.000 bağımsız gözlem varmış gibi davranırdık ve sonuç olduğundan daha kesin görünürdü.

## 23 · Fark şans mı? İki ek kanıt (1:35 · toplam 25:35)

Bootstrap'i iki ek kanıtla destekledik. Birincisi, başka müşteri ayrımları. Ayrım, hangi müşterilerin train'e, hangilerinin teste gideceğini belirleyen kura; seed de bu kurayı belirleyen sayı. Asıl ayrımımız seed 42. Dört farklı seed ile müşterileri yeniden ayırdık ve iki modeli her seferinde baştan eğittik. Deney I'in skoru ayrımdan ayrıma değişiyor, ama fark beşinde de pozitif: en az 0,018, en çok 0,027. Yani seed 42, Deney II'yi kayıran şanslı bir ayrım değil. Bir sınırlama var: ön işlemedeki eşikler ve seçilen 12 özellik seed 42'nin train müşterilerinden öğrenildi ve burada sabit tutuldu.

İkincisi McNemar testi. Bu test sadece iki modelin farklı cevap verdiği satırlara bakıyor; 1.602 satır. Modeller eşit iyi olsaydı bu satırlar yazı-tura gibi yarı yarıya bölünürdü, yaklaşık 801'e 801. Gözlenen ise 932 satırda Deney II, 670 satırda Deney I haklı. p-değeri şunu söylüyor: modeller gerçekten eşit olsaydı bu kadar dengesiz bir sonucun şansla çıkma olasılığı 7 çarpı 10 üzeri eksi 11, yani yüz milyarda 7. Ama bu test aynı müşterinin 8 ayını bağımsız sayıyor, bu yüzden olasılığı olduğundan küçük gösteriyor. Asıl kanıtımız bootstrap; McNemar'ı sadece destek olarak veriyoruz.

## 24 · Hangi adım işe yaradı? Ablation (0:50 · toplam 26:25)

Farkı hangi adım yarattı? Ablation şu demek: Deney I'den başlayıp ön işleme adımlarını tek tek ekledik ve her adımın katkısını ölçtük. Grafikteki her nokta bir model, dikey çubuk o adımın güven aralığı.

Tek büyük sıçrama doldurma adımında: artı 0,021, yani iki deney arasındaki farkın tamamı. Temizleme tek başına anlamsız: çöpü NaN yapmak yetmiyor, yerine doğru değeri koymak gerekiyor. Özellik üretimi, encoding ve seçim F1'i değiştirmedi; ama seçim modeli 50'den 12 özelliğe indirip üç kat hızlandırdı. Sağdaki grafikte en çok kazanan sınıfın Good olduğu görülüyor.

## 25 · Ek deneyler (0:50 · toplam 27:15)

Kararlarımızı alternatiflerle de karşılaştırdık. Doldurmada müşteri bazlı yöntemler en iyisi; genel medyan F1'i 0,019 düşürdü, IterativeImputer ise 107 imkânsız negatif değer üretti. Binning hiçbir durumda iyileştirmedi; az kutulu, denetimsiz binning anlamlı olarak kötüleştirdi. Normalizasyon Gradient Boosting'i hiç değiştirmedi, KNN'yi çok iyileştirdi.

Sınıf ağırlığı ve SMOTE ilginç: Good ve Poor'u daha çok buluyor ama Standard'ı kaybediyor; macro F1 ve AUC aynı kalıyor. Yani model daha iyi olmuyor, sadece karar sınırı kayıyor. Toplam 24 karşılaştırmanın 9'u anlamlı; anlamsız sonuçları da raporladık.

## 26 · Sonuç (0:30 · toplam 27:45)

Tek cümleyle: bu veride ön işlemenin işe yarayan kısmı, kirli değerleri bulup aynı müşterinin diğer aylarından düzeltmek oldu. Gradient Boosting bunu kendi başına yapamıyor. Hiç satır silmeden eksik, çöp ve gürültülü değerleri düzelttik ve macro F1 her ayrımda arttı. Ölçek ve kodlama gibi biçim değişiklikleri ise ağaç modelini etkilemedi.

## 27 · Katkılar ve kaynaklar (0:15 · toplam 28:00)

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

**PCA neden F1'i düşürdü, normalizasyon neden hiç etkilemedi?**
Normalizasyon her kolonu kendi içinde ölçekliyor, sıralama değişmiyor; ağaç aynı müşterileri aynı yerden bölüyor. PCA kolonları karıştırıyor: borç ve Credit_Mix bilgisi birçok bileşene dağılıyor, ağaç bunları tek bölmeyle soramıyor. PCA sınıfa da bakmıyor; %95 varyans, sınıf bilgisinin %95'i demek değil. Doğrulama F1'i 0,686'dan 0,627'ye düştü.

**SMOTE neden Deney II'de yok?**
Ek deneyde denedik. Good ve Poor recall'unu artırdı ama Standard recall'unu düşürdü; macro F1 ve AUC değişmedi. Yani modele yeni bilgi katmadı, sadece karar sınırını kaydırdı.

**Veri yapay görünüyor; bu sonuçları etkiler mi?**
Histogramdaki düz basamaklar, scatter matrix'teki dikdörtgen bloklar ve 01 notebook'undaki istisnasız kurallar (ör. Credit_Mix = Bad iken asgari ödeme hiç "No" değil) verinin büyük ihtimalle yapay üretildiğini gösteriyor. Bu, gürültünün gerçek değerlerden kolay ayrılmasını ve ağaç modelinin güçlü olmasını açıklıyor. Yöntemimiz (müşteri içi düzeltme) genel bir fikir, ama elde ettiğimiz sayıları gerçek banka verisine doğrudan genellemiyoruz.
