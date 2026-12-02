# Son Durak

## Tür ve ton
- **Tür:** Gerilim / gizem.
- **Ana fikir:** Bir gece otobüsü şehirden çıkıyor. Yolculardan biri kayboluyor ve diğer yolcuların hiçbiri onu hatırlamıyor. Her bölüm bir ipucu verir ve iki seçeneğin de bir bedeli olduğu bir ikilemle biter (ikilem türleri dönüşümlü: ahlaki, güven, risk, kaynak, merak). İzleyicinin yorumlarda teori üretmesi hedeflenir.
- **Anlatıcı:** Dış anlatıcı (tek ses kimliği), ana karakterle karşısındaki biri gibi **"sen"** diye konuşur: "Koltuğa dönüyorsun. Teyze yok." / "Ne yapacaksın?" Ana karakterin adı yoktur; izleyici kendini onun yerine koyar. Anlatıcı yalnız senin gördüğünü ve duyduğunu anlatır; diğer karakterleri senin gözünden tanıtır (gizem erken açılmasın, izleyici "sen" olarak kalsın).
- **Ton:** Tempolu gerilim. Hızlı kurgu; her bölüm ilk 2-3 saniyede bir şok anı veya soruyla açılır. Atmosfer kısa tutulur, öncelik "ne oluyor?!" hissi ve izlenme süresi.
- **Gerçeklik seviyesi:** Belirsiz. Uzun süre doğaüstü gibi görünür; finalde gerçekçi bir açıklama gelir ama açıklanamayan küçük bir ayrıntı kalır.


## Dünya
- **Zaman ve yer:** Türkiye, günümüz. İstanbul'dan doğuya giden şehirlerarası gece otobüsü. 23:30'da otogardan kalkar; yolculuk bir gece sürer (hikâye bu tek gecede geçer).
- **Firma:** "Gece Yıldızı Turizm" (kurgusal). Muavin, ikram arabası, koltuk ekranları; bildik bir şehirlerarası yolculuk.
- **Atmosfer:** Gece, karanlık dağ yolu, telefonların çekmediği uzun bölümler. Kapalı alan: kaçacak yer yok, herkes şüpheli.
- **Kurallar (gizemin çerçevesi):** Kaybolan yolcunun izi yalnızca küçük nesnelerde kalır (bir eşya, bir bilet koçanı, bir fotoğraf). Diğer yolcular onu hatırlamaz; muavinin listesinde de yoktur. Telefon çekmediği için dışarıdan doğrulama yapılamaz. Açıklama finale kadar verilmez.

### Mekânlar (az mekân = görsel tutarlılık)
1. **Otobüsün içi (ana mekân):** 2+1 koltuk düzeni, bütün koltuklar yolculuk yönüne (öne) bakar, lacivert kumaş koltuklar, koltuk arkalarında küçük ekranlar, tavanda mor-mavi gece lambaları, en arkada tuvalet, önde şoför kabini ve muavinin katlanır koltuğu.
2. **Gece tesisi (03:00 molası):** "Kuşkonmaz Tesisleri" (kurgusal). Floresan ışıklı, neredeyse boş lokanta; çay ocağı, büfe, otopark.
3. **Benzin istasyonu (sefer sonuna doğru):** Dağ yolunda ıssız, tek pompalı istasyon; turuncu sodyum lamba, kapalı market.

Koltuk numaraları ipucu olarak kullanılır ama görselde yalnızca sahne tarifi isterse çizilir (ör. "13 numaralı koltuk boş").

**Otobüste yön yazımı (kalıcı kural, yalnız Son Durak, karar 2026-12-02):** Sahne tariflerinde (`gorsel`) "karşı tarafında", "karşısındaki" gibi ifadeler yazılmaz; Gemini bunları karşılıklı koltuk diye çiziyor. Yerine "koridorun öbür yanında", "ön sırada", "arka sırada" yazılır. Oturan biri başka yöne bakıyorsa koltuğun değil, başının döndüğü yazılır ("öne dönük oturuyor, başını çevirip … bakıyor"). Koltuk yönü kuralının prompt metni: `kod/gorsel.py` (`OTOBUS_KOLTUK`).

### Renk paleti (tüm görsellerde)
- Dış mekân: gece laciverti, siyah dağ silüetleri, sodyum lamba turuncusu.
- Otobüs içi: soğuk mavi-mor gece ışığı, lacivert koltuklar.
- Tesis: soluk yeşilimsi floresan beyazı.


### Altyazı ve kart renkleri (yalnız Son Durak, karar 2026-12-01)
- Altyazı herkes için beyaz; o an okunan kelime hardal sarısı (#E8B82D) vurgulanır. Karaktere özel konuşma rengi yok.
- Seçim kartında A ve B aynı görünür: koyu lacivert zemin, hardal sarısı kenar ve harf. Değerler `kod/montaj.py` başındaki sabitlerde.

## Karakterler
Toplam 6 karakter. Çizim stili (2B karakter, 2.5D sahne) ve prompt metni tek yerde: `kod/gorsel.py` (bkz. `CLAUDE.md` → Görsel stil). Kıyafetler bütün sezon boyunca **değişmez** (tutarlılık için).

- **Görünüş** satırı her görsel prompt'una otomatik girer: yalnızca beden, yüz, saç ve giyilenler yazılır.
- **Eşyalar** satırı prompt'a girmez: elde taşınanlar yalnızca sahne tarifi (`gorsel`) isterse çizilir.

### Sen (ana karakter)
- **Rol:** İsimsiz ana karakter; izleyicinin kendisi. Anlatıcı "sen" diye hitap eder. Fatma Teyze'yi hatırlayan tek kişi.
- **Kişilik:** Meraklı, gözlemci, biraz inatçı. Kararları izleyici verir, bu yüzden belirgin bir kişilik dayatılmaz.
- **Görünüş:** ~20 yaş, androjen görünüm. Kısa dağınık siyah saç. **Hardal sarısı** kapüşonlu sweatshirt, açık mavi kot, beyaz spor ayakkabı, boynunda beyaz kulaklık.
- **Eşyalar:** Siyah sırt çantası (zarf içinde saklanır).
- **Koltuk:** 12 (iki kişilik sırada cam kenarı).
- **Referans:** `karakterler/sen.png`

### Fatma Teyze (kaybolan yolcu)
- **Rol:** Yan koltuktaki (13) yolcu. Yolculuğun başında sana bir zarf verip "Son durağa kadar açma" der. Tesis molasından sonra yok olur; kimse onu hatırlamaz.
- **Kişilik:** Sıcak, konuşkan ama bir şeyden korkuyor; sık sık pencereden arkaya bakar.
- **Görünüş:** ~65 yaş, kısa ve tombul. Gri saç topuz, ince altın çerçeveli gözlük. **Bordo** hırka, altında çiçekli koyu mavi elbise, siyah ortopedik ayakkabı.
- **Eşyalar:** Kahverengi deri el çantası.
- **İz bırakan nesneler:** Zarf, gözlüğü, hırkasından düşen bordo düğme.
- **Referans:** `karakterler/fatma.png`

### Rıza Usta (şoför)
- **Rol:** Şüpheli. Yılların şoförü, bu güzergâhı ezbere bilir.
- **Kişilik:** Az konuşur, sert, yoldan başka bir şeye bakmaz. Sorulara "Ben yola bakarım" diye cevap verir.
- **Görünüş:** ~55 yaş, iri yapılı. Kalın gri bıyık, kısa kırçıl saç, kalın kaşlar. Beyaz gömlek üstünde **gri** örgü yelek, koyu gri kumaş pantolon, bileğinde eski metal saat.
- **Eşyalar:** Ön camda asılı tesbih (yalnızca kabin sahnelerinde).
- **Referans:** `karakterler/riza.png`

### Kerem (muavin)
- **Rol:** Şüpheli. Biletleri kontrol eden, ikram dağıtan genç muavin. Yolcu listesi onun elinde.
- **Kişilik:** Güler yüzlü, aceleci, işini kaybetmekten çekinir; sorular zorlaşınca konuyu değiştirir.
- **Görünüş:** ~24 yaş, zayıf. Yanlara kısa, üstte jöleli siyah saç. Beyaz gömlek üstünde firmanın **kırmızı** yeleği (göğsünde sarı yıldız logosu), siyah pantolon, yakasında isimlik.
- **Eşyalar:** Tablet / yolcu listesi.
- **Referans:** `karakterler/kerem.png`

### Murat Bey (yolcu)
- **Rol:** Şüpheli. Ön sıralarda oturan iş insanı.
- **Kişilik:** Gergin, kibirli, sürekli telefonla konuşmaya çalışır (çekmediği hâlde). Bir şey sakladığı belli.
- **Görünüş:** ~40 yaş. Geriye taranmış koyu kahve saç, kısa sakal. **Lacivert** takım elbise, beyaz gömlek, gevşetilmiş bordo kravat.
- **Eşyalar:** Siyah deri evrak çantası, akıllı telefon.
- **Not (renk çakışması):** Bordo kravat Fatma'nın rengiyle, lacivert takım koltuklarla çakışıyor. Bölüm 1-2'de gösterildiği için değiştirilmez. Gerektiğinde hikâye içinden çözülür: gerildikçe ceketini ve kravatını çıkarır (beyaz gömlek öne çıkar).
- **Referans:** `karakterler/murat.png`

### Ayla (yolcu)
- **Rol:** Şüpheli. Nöbetten çıkıp memleketine giden hemşire.
- **Kişilik:** Sakin, yorgun, dikkatli; az konuşur ama her şeyi fark eder. Yardımsever görünür.
- **Görünüş:** ~28 yaş. Uzun kızıl-kahve saç, at kuyruğu. **Yeşil** hemşire forması üstünde **bej** trençkot, beyaz terlik-ayakkabı, boynunda kablosuz kulaklık.
- **Referans:** `karakterler/ayla.png`

### Renk özeti (karakterleri karanlıkta ayırt etmek için)
| Karakter | İmza renk |
|---|---|
| Sen | Hardal sarısı |
| Fatma Teyze | Bordo |
| Rıza Usta | Gri |
| Kerem | Kırmızı |
| Murat Bey | Lacivert |
| Ayla | Yeşil + bej |


## Ana olay örgüsü
**Sezon 1: 8 bölüm, tek gece (23:30 → sabah 07:00).**

### Gerçek (izleyiciye finalde açıklanır)
- **20 yıl önce** bu dağ yolunda bir Gece Yıldızı otobüsü uçurumdan yuvarlandı. Firma, frenlerin arızalı olduğunu bildiği hâlde otobüsü sefere çıkarmıştı; kazayı "şoför hatası" diye örtbas etti.
- **Fatma Teyze** kazada oğlu Cem'i kaybeden anne. Yıllarca uğraşıp firmanın fren raporunu ve gerçek yolcu listesini ele geçirdi. Son durakta onu bekleyen bir gazeteciye götürüyor. Yakalanacağını sezdiği için delilleri zarfa koyup sana verdi.
- **Murat Bey**, firma sahibinin oğlu ve hukuk işlerini yürüten kişi. Fatma'yı durdurmak için otobüste.
- **Kerem**, işini kaybetmemek için Murat'ın emirlerine uydu: tesiste Fatma'yı yolcu listesinden sildi, çantasını kaldırdı, "o koltuk boştu" dedi. Bölüm 4'te "eski kaza" söylentisini anlatması da bu yüzden: seni korkutup susturmak ister ("Bu yolda böyle şeyler olur, boş ver").
- **Rıza Usta**, 20 yıl önceki kaza otobüsünün muaviniydi. Suçun şoför arkadaşına yıkıldığını biliyor ve yıllardır susuyor. Bagaj kapaklarını o açıp kapattığı için tesiste bagaja bir şey konduğunu **gördü ve sustu**. Bu gece de susmayı seçiyor, ta ki dönüm noktasına kadar; dönüşü bu yüzden ağır basar.
- **Ayla**, kazadan sağ kurtulan çocuklardan biri (o zaman 8 yaşındaydı). Fatma'yı tanıdı ama Murat tesiste onu tehdit edince sustu.
- **Fatma nerede?** Tesiste Murat, Fatma'nın çayına uyuşturucu bir ilaç kattı; Fatma ayakta duramaz hâle gelince Murat ve Kerem onu **otobüsün bagajına** kilitledi. Ayla hemşire olduğu için bu uyuşukluğu tanıdı. Gece boyunca duyulan "tıkırtılar" ve "hayalet" izlenimi bundan.
- **Neden kimse hatırlamıyor?** Hatırlamıyorlar; susuyorlar. Diğer yolcular zaten uyuyordu. Hatırlayan ama yalan söyleyenler: Kerem, Murat, Ayla, Rıza Usta.

### Açıklanamayan ayrıntı (doğaüstü kapı aralık kalır)
Zarftaki 20 yıllık fotoğrafta, kaza otobüsünün **12 numaralı koltuğunda** hardal sarısı kapüşonlu bir çocuk oturuyor: senin koltuğun, senin kapüşonun. Fotoğraf Bölüm 5'te görünür ama kimse üzerinde durmaz; ayrıntı yalnızca Bölüm 8'in son karesinde yakın planla gösterilir. Hiç açıklanmaz (Sezon 2 kancası).

### Bölüm bölüm büyük rota
1. **Kalkış.** Otogar, 23:30. Fatma Teyze yanına oturur, sohbet eder, sürekli arkaya bakar. Sana bir zarf verir: "Son durağa kadar açma, kimseye gösterme." Şüphelilerle hızlı tanışma. 03:00 tesis molası. Döndüğünde 13 numara boş. Kerem: "O koltuk baştan beri boştu."
2. **Kimse hatırlamıyor.** Herkese sorarsın; Murat ve Ayla "görmedim" der, liste temiz. Yerde bordo bir düğme bulursun. Otobüs tesisten çıkar; telefon çekmiyor.
3. **İlk çatlak.** Fatma'nın gözlüğünü bulursun (Murat'ın koltuğunun altında). Ayla'nın ellerinin titrediğini fark edersin. Kerem konuyu değiştirir.
4. **Hayalet otobüs.** Kerem "eski kaza" söylentisini anlatır: bu yolda yolcular bazen olmayan biriyle yolculuk ettiğini söyler. Kerem ikram arabasıyla gelip sana bir bardak çay uzatır: "Sıcak, iç de kendine gel." Bardak yakın planda gösterilir, hiçbir şey açıklanmaz (A3 seçildiyse Ayla'nın "Çayı içme" uyarısı bu anı iki kat gerer; B3 seçildiyse uyarı hiç olmamıştır). Koltuk ekranları bir anlığına parazit yapar. Otobüsün altından ritmik tıkırtılar gelir. İzleyici doğaüstüne inanmaya en yakın an.
5. **Zarf.** Zarfın tamamı açılır: 20 yıl önceki yolcu listesi, fren raporu, eski bir fotoğraf. Murat zarfın sende olduğunu bilir (A4 seçildiyse Kerem'den erken öğrenmiştir). **Süre istisnası (geçici, yalnız bu bölüm, karar 2026-12-02):** açıklama bölümü olduğu için 90 sn sınırı aşılır (~2 dk); `senaryo.py` ve `montaj.py` süre uyarısı yok sayılır.
6. **Benzin istasyonu.** Kısa mola. Ayla itiraf eder: kazadan kurtulan çocuktu, Fatma'yı tanıdı, tehdit edildi. Çayı da kendi ağzından açıklar, anlatıcı açıklamaz: "Molada Murat teyzenin çayına bir şey kattı. On dakika sonra ayakta duramıyordu. Ben hemşireyim... o uyuşukluğu tanırım." Tıkırtının bagajdan geldiği anlaşılır. Murat herkesi otobüse geri bindirmeye çalışır.
7. **Yüzleşme.** Bagaj açılır, Fatma baygın bulunur. Murat zarfla kaçmaya çalışır (B5-A seçildiyse zarf zaten ondadır, B5-B seçildiyse senden kapar). Rıza Usta her iki yolda da 20 yıllık susuşunu bu bölümde bozar: kaza otobüsünün muavini olduğunu, bu gece bagajı gördüğünü söyler.
8. **Son durak.** Sabah, şehir terminali. Gazeteci bekliyordur; elde kalan delil teslim edilir. Kanıtın gücü, Murat'ın gözaltına alınıp alınmadığı ve Fatma'nın durumu B5, B6 ve B7'ye göre değişir (bkz. "Hatırlanan seçimlerin etkisi"). Fotoğraf her yolda sende kalır. Son kare: açıklanamayan ayrıntı. Final ikilemi olup olmayacağına finale gelince karar verilir.


## Dallanma noktaları
Kural: Her bölüm sonunda iki seçenek (A / B). Seçim en az bir sonraki bölümün **seçime bağlı açılışını (ilk 10–20 sn)** değiştirir. Stok bölüm üretilmediği için (karar 2026-11-29) seçim, hikâye daha sürükleyici olacaksa bölümün daha büyük kısmını ve sonraki bölümleri de değiştirebilir; bölümler bu yüzden esnetilebilir. Seçimin etkisi sonraki bölümlerde küçük ayrıntılarla (replik, nesne, bir karakterin tavrı) görünür kalır. Bir seçim, ana rotadaki olayı (ör. zarfın açılması) engellemez; yalnızca nasıl ve kimin üzerinden olacağını değiştirir.

- **Seçilmeyen yolun ipucu kaybolabilir (bilinçli, karar 2026-11-29).** Bir seçeneğin getirdiği ipucu, o seçenek seçilmezse sonsuza dek görülmez. İzleyici diğer yoldan tamamen vazgeçtiğini hisseder; bu merakı besler. Ana çözüm için şart olan ipucu ise ortak sahnelerde verilir.
- **Her seçenek bir kazanç + bir kayıp taşır.** Birinde yalnız kazanç varsa o seçenek ağır basar ve oy bölünmez (hedef %50-50).

Kazanan seçimler `durum.json`'a yazılır. İki seçim sonraki bölümlerde küçük ayrıntılarla geri döner ("hatırlanan seçimler"): **B1** (zarf) ve **B3** (kime güvendin).

| Bölüm sonu | İkilem | A seçilirse | B seçilirse | Ana rotaya dönüş |
|---|---|---|---|---|
| **1** | Teyze kayıp. Zarfı şimdi açacak mısın? | **A: Zarfı aç.** Bölüm 2 açılışında yalnızca ilk sayfaya bakarsın: tarihli bir yolcu listesi, ne olduğunu anlamazsın; birileri yaklaşınca saklarsın. Merak artar. | **B: Söz verdin, açma.** Zarfı çantanın dibine saklarsın. Murat'ın çantana baktığını fark edersin. | Bölüm 5'te zarfın tamamı açılır (A: bildiğin listeyi şimdi anlarsın; B: ilk kez görürsün). |
| **2** | Kimse hatırlamıyor. Ne yapacaksın? | **A: Şoföre git, otobüsü durdurmasını iste.** Rıza Usta durdurmaz, "Ben yola bakarım" der. Ama aynada sana uzun bakar: bir şey bildiğini anlarsın. | **B: Sessizce kendin ara.** Koltuk aralarını ararsın, Kerem seni izler. | Her iki yolda da Bölüm 3'te gözlük Murat'ın koltuğunun altında bulunur. |
| **3** | Önce kiminle konuşacaksın? (güven; Ayla gözlüğü Bölüm 3'te zaten görür, gizli olan gözlük değil konuşmadır. Murat o sırada uyuyor.) | **A: Ayla'yla baş başa konuş.** Kazanç: Ayla bir şey anlatmaz ama sana "Çayı içme" diye fısıldar; sana güvenir (Bölüm 6 itirafı kendiliğinden gelir). Kayıp: Murat uyanıp ikinizi birlikte görür; Ayla korkup Bölüm 6'ya kadar bir daha seninle konuşmaz, Murat seni izlemeye başlar. Murat'ın hazırlıksız anı kaçar. | **B: Murat'a doğrudan sor.** Kazanç: Murat uykudan hazırlıksız yakalanır, ağzından kaçırır ("O kadın zaten..." deyip susar); teyzeyi gördüğü, yani yalan söylediği kanıtlanır. Kayıp: Murat sinirlenir, gözlüğü "yerde buldum" diye alır, artık sana düşman gözüyle bakar; "Çayı içme" uyarısı hiç gelmez. | Bölüm 4'te Kerem hayalet hikâyesini anlatır; her iki durumda da tıkırtılar başlar. |
| **4** | Tıkırtılar başladı, ekranlar parazit yaptı. Ne yapacaksın? (merak) | **A: Sesin kaynağını ara.** Kazanç: arka tuvaletin yanındaki kapağı kaldırırsın, sesin bagajdan geldiğini öğrenirsin. Kayıp: Kerem seni yakalar ve Murat'a haber verir; Murat zarfın sende olduğunu erken anlar. | **B: Kerem'in tabletini al.** Kazanç: yolcu listesinde "F. Yıldırım, 03:12'de silindi" kaydını görürsün; Kerem'in yalanı kanıtlanır. Kayıp: ses o sırada kesilir, kaynağını kaçırırsın. | Bölüm 5'te zarfın tamamı açılır. |
| **5** | Murat zarfın sende olduğunu biliyor. Zarfla ne yapacaksın? (kaynak) | **A: Zarfı ver, fotoğrafı sakla.** Kazanç: Murat seni rahat bırakır. Kayıp: fren raporu ve liste Murat'a geçer; finalde kanıt zayıflar. | **B: Zarfı ne olursa sakla.** Kazanç: bütün deliller sende kalır. Kayıp: artık açık hedefsin; Murat çantanı ve telefonunu alır. | Her iki yolda da Bölüm 6'da benzin istasyonunda durulur. Fotoğraf iki yolda da sende. |
| **6** | Benzin istasyonu. Ayla itiraf etti, ses bagajdan geliyor. Ne yapacaksın? (risk) | **A: Bagajı açmaya çalış.** Kazanç: Fatma'nın sesini duyarsın, yaşadığını öğrenirsin. Kayıp: Murat'la kapışırsın, bagaj kilitli kalır (anahtar Kerem'de). | **B: Sabit telefona koş.** Kazanç: hat üç saniye açılır, terminale "otobüste" diyebilirsin; finalde gazeteci ve polis hazırdır. Kayıp: döndüğünde otobüs kalkmak üzeredir, Murat bagajın önündedir. | Bölüm 7'de bagaj her durumda açılır. |
| **7** | Fatma bulundu, Murat zarfla kaçıyor. Ne yapacaksın? (ahlaki) | **A: Murat'ın peşinden koş.** Kazanç: delil (zarf) kurtulur. Kayıp: Fatma'yı baygın hâlde bırakırsın; final buruk olur (Fatma hastaneye kaldırılır, sana teşekkür edemez). | **B: Fatma'nın yanında kal.** Kazanç: Fatma kendine gelir, sana Cem'i anlatır. Kayıp: Murat zarfla kaçar; finalde gözaltı olmaz. | Rıza Usta'nın itirafı her iki yolda Bölüm 7'dedir. Bölüm 8'de elde kalan delil gazeteciye teslim edilir. |
| **8** | Final. İkilem olup olmayacağına finale gelince karar verilir. | — | — | Son kare: fotoğraftaki 12 numaralı koltuk ve hardal sarısı kapüşon. |

### Seçilmeyen yol sekansı (kalıcı kural, Bölüm 2'den itibaren her bölümde)
- Her bölümde, önceki bölümde **seçilmeyen** seçeneği hatırlatan kısa bir sekans bulunur (Bölüm 1'de yoktur; önceki seçim bilgisi `durum.json`'dan gelir).
- Amaç: (1) önceki bölümü kısaca hatırlatmak, (2) yeni gelen izleyiciye önceki bölümü de merak ettirmek, (3) o seçim yapılsaydı ne olacağının **asla bilinmeyeceği** hissini vermek. Seçilmeyen yolun sonucu gösterilmez ve açıklanmaz, yalnızca ima edilir.
- **Yeri sabit: bölümün açılışı.** Kanca ilk 3 saniyede kurulur; sekans gerekirse 1–2 sahne sürebilir (karar 2026-12-01); bölümün 8–12 sahnesinden biri sayılır. İçerik bölüm senaryosunda belirlenir; görünüşü ve okunuşu aşağıdaki "Kanca sahnesi" kuralına uyar. Bu sahne boyunca ekranın üstünde bölümün `kanca` yazısı durur (kural, `CLAUDE.md` → Senaryo yazım kuralları).
- **Biçim dönüşümlü (karar 2026-11-29):** Her bölüm "Ya … -saydın?" kalıbıyla açılmaz. Sırayla: soru ("Ya şoförü durdursaydın?"), hüküm ("Şoförü durdurmadın. Bunun bir bedeli olacak."), seçilmeyen nesnenin sessiz karesi + tek cümle. Dramatik ve geleceği işaret eden cümleler tercih edilir: "Bu kararın sonuçları olacak.", "O kapı artık hep kapalı kalacak."
- **Oy sonucu sayıyla seslendirilmez (karar 2026-11-29):** Sayılar seslendirmede uzun sürüyor. Anlatıcı yalnız sonucu söyler: "B'yi seçtiniz. Bunun sonuçları olacak." / "Çoğunuz zarfı açtı." Oy sonucunu eklemek yine bölüm bölüm kullanıcıya sorulur.

### Kanca sahnesi: ayrı bir zaman gibi hissettir (kalıcı kural, yalnız Son Durak, karar 2026-11-28)
- **Sorun:** Bölüm başındaki kanca sahnesi (Bölüm 2'den itibaren seçilmeyen yol sekansı, 1–2 sahne) bölümün geri kalanıyla aynı görünüp aynı okunursa izleyici onu olayın devamı sanıyor. Kanca, hikâyenin "şimdi"sinden ayrı bir an (olmayan bir ihtimal, geçmiş ya da ileri bir an) olarak hissedilmeli.
- **Görsel: normal ışık (güncelleme 2026-12-02).** Kanca sahnesi bölümün diğer sahneleriyle aynı ışık ve palette çizilir; ayrı kontrast tonu kullanılmaz (önceki bölümlerdeki soluk ton eski uygulamadır). "Başka bir zaman" hissini fısıltı, kanca yazısı ve sahnenin içeriği verir.
- **Ses: anlatıcı fısıldar.** Kanca cümlesi(leri) anlatıcının aynı sesiyle ama **fısıltıyla** okunur; sekans bitince normal anlatıma dönülür. Ortam sesi kanca sahnesinde de bulunur ama fısıltıyı bastırmaz.
- **Uygulama durumu:** Fısıltı, cümlenin `ton` alanıyla verilir (ör. `"whispering, ominous"`, Bölüm 4). `gorsel` alanına ton/ışık farkı yazılmaz.

### Hatırlanan seçimlerin etkisi
- **B1 (zarf):** Bölüm 1'de A seçildiyse Fatma finalde "Açtın, değil mi? İyi ki açmışsın" der; B seçildiyse "Sözünü tuttun" der.
- **B3 (güven):** A seçildiyse Ayla Bölüm 6'daki itirafı sana kendiliğinden yapar; B seçildiyse ancak sen sıkıştırınca anlatır.
- **B5 + B7 (delil):** B5-B ve B7-A birlikte seçildiyse bütün deliller teslim edilir, Murat ve Kerem gözaltına alınır. B5-A seçildiyse rapor ve liste Murat'tadır; B7-A ile peşinden koşup zarfı geri alırsın, B7-B ile kanıt yalnız fotoğraf + Rıza'nın ve Ayla'nın tanıklığına kalır.
- **B6 (telefon):** B seçildiyse terminalde polis de bekler; A seçildiyse yalnız gazeteci.
- **B7 (Fatma):** A seçildiyse Fatma finalde hastanededir, teşekkürü bir not/mesajla gelir; B seçildiyse yüz yüze teşekkür eder ve Cem'den söz eder.
