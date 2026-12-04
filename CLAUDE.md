# Proje: AI ile interaktif hikâye videoları

Instagram/TikTok için yapay zekâ çizimli, yapay zekâ seslendirmeli, seçmeli hikâye videoları üreten **yarı otomatik** bir Python pipeline'ı.
Her bölüm bir ikilemle biter; izleyici yorum veya anketle seçer, kazanan seçim bir sonraki bölümün girdisi olur.

İletişim dili: **Türkçe**. Geliştirici: 3. sınıf yazılım mühendisliği öğrencisi.
Platform: **macOS (Apple Silicon)** ana cihaz + **Windows** ikinci cihaz. Proje GitHub üzerinden iki cihazda sürdürülür.

### Çapraz platform kuralları (kod yazarken uy)
- Yollar her zaman `pathlib.Path` ile kurulur; elle `/` veya `\` birleştirilmez, sabit mutlak yol yazılmaz.
- Dosyalar her zaman `encoding="utf-8"` ile açılır (Windows varsayılanı UTF-8 değil).
- Dış programlar (`ffmpeg`) PATH'ten bulunur: `shutil.which("ffmpeg")`.
- Altyazı fontu sistem klasöründen değil, projedeki `varliklar/fontlar/` klasöründen yüklenir (Mac ve Windows font yolları farklı).
- `subprocess` çağrılarında komut liste olarak verilir, `shell=True` kullanılmaz.

### Token tasarrufu (Claude için)
- Bu projede **superpowers süreç becerilerini kullanma**: brainstorming, writing-plans, tasarım/spec belgesi yazma, bağımsız inceleme ajanları, subagent-driven-development, TDD. İsteneni doğrudan yap. Kullanıcı açıkça isterse kullanılabilir.
- Alt ajan başlatma; gereksiz dosya okuma. Küçük değişiklikte mevcut testleri çalıştırmak yeterli.
- Bir iş bitince yeni oturum **açma**; sıradaki adımı söyle, oturumu kullanıcı açar.

## Kuralların yeri (tek kaynak, karar 2026-12-01)
Her kural tek yerde yazılır, diğer dosyalar yalnız oraya işaret eder: **genel kural** (her hikâye) → bu dosya; **hikâyeye özel** → o hikâyenin `hikaye.md`'si; **sayısal değer** (süre, boyut, renk, sınır) → ilgili `kod/*.py` başındaki sabit; **adım ve komut** → `KULLANIM.md` (kural tekrarlamaz). Yeni kural eklerken kapsamı (genel / hikâyeye özel / geçici istisna) kullanıcıya sorulur ve yanına yazılır.

## Alınmış kararlar
- **Araçlar:** Claude (senaryo; **API kullanılmaz**, Claude Code üzerinden Pro aboneliğiyle), Gemini **uygulaması** (görsel; **API kullanılmaz**, ücretli olduğu için. Görseller uygulamada elle üretilir, kod prompt'u hazırlar ve dosyayı yerleştirir), ElevenLabs (seslendirme; istenirse efekt ve müzik).
- **Çalışma şekli:** Yarı otomatik. Kod tekrar eden işleri yapar (API çağrıları, dosya indirme ve adlandırma, montaj, altyazı, durum kaydı). Yaratıcı kararları kullanıcı verir.
- **Görsel stil:** 2B karakterler (koyu kontur, iki tonlu gölge, orta detay), 2.5D sahneler (derinlik mekândan gelir). Prompt metninin **tek kaynağı** `kod/gorsel.py` (`STIL`, `SAHNE_DERINLIK`, `SAHNE_ISIK`); stil değişikliği orada yapılır, başka dosyaya kopyalanmaz. Referans sırası: karakterler, sonra `karakterler/stil-sahne.png` (sahne) ya da `karakterler/stil.png` (karakter sayfası, seçim kartı). Karakter görünüşü ve mekân/palet `hikaye.md`'den otomatik okunur.
- **Format:** Dikey 9:16, bölüm başına 45–90 sn, 8–12 sahne, altyazılı.
- **Hikâyeler:** Henüz yok. Her hikâye kendi klasöründe: `hikayeler/<ad>/` (`hikayeler/_sablon/` kopyalanarak başlanır). Kod hiçbir hikâyeye bağlı değil; hikâye klasörünü senaryo yolundan bulur. Hedef: hikâyeden bağımsız bir video motoru.

## Bir bölümün akışı (kullanıcının gözünden)
Adımlar sohbetten yürütülür: kullanıcı "görselleri hazırla", "sesleri üret", "3. sahneyi b ile önizle" der, Claude ilgili modülü çalıştırır (komutlar: `KULLANIM.md`). Hedef: bölüm başına 20–40 dk.
1. **Senaryo:** "Bölüm N'in senaryosunu yaz" → Claude hikâyenin `hikaye.md` ve `durum.json`'ından `hikayeler/<ad>/bolumler/bolum_NN/senaryo.json` yazar. Başlamadan önce önceki bölümün oy sonucunun açılışa eklenip eklenmeyeceğini sorar. **Kontrol noktası:** kullanıcı okur, düzenler.
2. **Görsel:** `gorsel.py` istekleri hazırlar; kullanıcı Gemini uygulamasında üretir, Claude `--yerlestir` ile yerleştirir (varyant `b`/`c` isteğe bağlı).
3. **Ses:** `ses.py`. **Kontrol noktası:** kullanıcı dinler, gerekirse tek cümleyi yeniden ürettirir.
4. **Montaj:** `montaj.py` → `video.mp4`.
5. **Kapak (her bölümde):** `kapak.py` → `kapak.png`; toplam bölüm sayısı yazılmaz (sürpriz kaçmasın).
6. **Yayın:** video kapakla yüklenir; kazanan seçim ("B kazandı") sohbette `durum.json`'a işlenir.

## Senaryo yazım kuralları (her bölüm, kalıcı)
Kaynak: "Seçmeli hikâye videolarını tutturma rehberi" (26.11.2026). Hikâyeye özel kurallar `hikaye.md`'de.
- **Açılış (ilk 2 sn):** İlk cümle soru ya da gerilim açar; sessizlik, selamlama, "bugünkü bölümde" yok. İlk 3 saniyede özel isim yerine rol kullanılır ("Ayşe Hanım" değil "öğretmen"). Sessiz izlendiğinde de merak uyandırmalı. **Kanca yazısı (kural 2026-11-28):** Her bölümde, **1. bölüm dahil**, `kanca` alanı zorunlu (kapsam 2026-12-01); en fazla 6 kelime, ilk kareden açılış sahnesinin (1. sahne) sonuna kadar ekranın üstünde durur. Anlatımı tekrar etmez, sessiz izleyene bir şey katar. `senaryo.py` kanca yoksa hata verir.
- **Kanca türleri, dönüşümlü:** sonuçtan başla · seçimin bedeli · gizemli nesne/ses · doğrudan soru · kural ihlali. Bölüm 2'den itibaren açılıştaki seçilmeyen yol sekansı "seçimin bedeli" kancası olarak yazılır; kanca ilk 3 saniyede kurulur, sekans gerekirse 1–2 sahne sürebilir (karar 2026-12-01); biçimi dönüşümlüdür (soru / hüküm / sessiz nesne karesi). Oy sonucu kural değil, bölüm bölüm kullanıcı karar verir ve sayıyla seslendirilmez (bkz. akış adım 1).
- **Tempo:** Sahne başına süre ya da kelime sınırı yok; diyalog ne gerektiriyorsa o kadar sürer (karar 2026-12-01). Sınır yalnız bölüm süresidir (45–90 sn). Gerilim anında kısa cümleler.
- **İkilem:** İki seçenek de bir şey kaybettirir (bariz doğru yok, hedef %50-50). Seçenek metni en fazla 4–5 kelime (anlatıcı kartta soruyu ve seçenekleri "A: …. B: …." diye okur; okunduğunda da doğal olmalı). Değer çatışması olur, bilgi testi değil. Seçim için gereken bilgi bölümde verilmiş olur. Üçüncü yol sunulmaz. Türler dönüşümlü: ahlaki, güven, risk, kaynak, merak.
- **Diyalog doğal konuşma dilinde (karar 2026-11-28):** Replikler yazı dili değil, konuşma dili ("Yok... görmedim.", "Mavi ceketli?"); `...` duraksama verir. Her repliğe kısa İngilizce `ton` yazılır ("impatient, slightly annoyed"); seslendirmede `[ton]` etiketi olur, altyazıda görünmez. Sahne süresini korumak için daha uzun, gerçekçi diyaloglar yazılabilir.
- **Sahne görsel tarifi (`gorsel` alanı, kural 2026-11-29):** Yalnızca kadraj, poz, hareket, bakış yönü ve sahneye özgü nesneyi yazar. Karakterin kıyafeti/görünüşü ve mekânın genel ışığı tekrar yazılmaz (prompt'a referans görselden, `hikaye.md` Görünüş ve Mekânlar satırlarından zaten girer). Karakterler `hikaye.md`'deki adıyla anılır; kalabalık karede ayırmak gerekirse yalnız imza renk tek kelimeyle eklenir ("kırmızı montlu"). Işık normalden farklıysa (ör. ekran ışığı, fener) yazılır. Elde taşınan eşya ve koltuk numarası yalnızca sahne için önemliyse yazılır; yazılmayan çizilmez.
- **Kapanış:** Son sahnenin son cümlesi ikilemi **soru sormadan** kurar (hüküm ya da durum); soruyu yalnız seçim kartı (`ikilem.soru`) sorar. Anlatıcı ikisini art arda okuduğu için peş peşe iki soru olmaz ve kart son cümleyi tekrar etmez (kural 2026-11-29, güncelleme 2026-11-30). Örnek: son cümle "İkisini birden kurtaramazsın." ise kart "Kimi seçeceksin?" der. Mümkünse son kare açılış karesine görsel ya da sözel bağlanır (tekrar izlemede kopukluk olmasın).
- **Tutarlılık:** Özel isimlerin telaffuzu bir kez test edilir; sorunlu olan fonetik yazımla `hikaye.md`'ye kaydedilir ve hep öyle yazılır.
- **Seçimin sonucu hissedilir:** Kazanan seçim sonraki bölümde sahneyi, bir repliği ya da bir karakterin kaderini görünür biçimde değiştirir. İkilem yazılırken iki dalın kaba taslağı da çıkarılır.

## Üretim ve yayın standartları (rehberden, kalıcı)
Tam metin: `docs/rehber/secmeli-hikaye-rehberi-2026-11-26.pdf`. Yayın, oylama, metrik ve kontrol listesinin özeti beyin kasasında (`🏰 300-Projects/AI-Hikaye-Videolari/Yayin-Sureci.md`).
- **Kurgu:** Ekranda her 2–3 sn'de bir şey değişir. Zoom yönü sırayla değişir. Gerilimde kısa kesmeler + ses vuruşu. İlk 0.5 sn sessiz olmaz.
- **Altyazı:** büyük, kalın, 2–4 kelime; alt %20 ve sağ kenar boş. Renkler hikâyeye özeldir (`hikaye.md` → "Altyazı ve kart renkleri": Vurgu, Zemin; yazılmazsa `kod/montaj.py` varsayılanı); karaktere özel konuşma rengi yok. ı/ş/ğ kontrol edilir.
- **Ses:** sesler sezon boyunca sabit; hız 1.2 (ElevenLabs `speed`; İngilizce ölçü olan 160–180 kelime/dk Türkçeye uymuyor, kulakla seçildi 2026-11-28); kanca cümlesi ayrı üretilip en iyisi seçilir; her sahnede en az bir ortam sesi; ikilem anında aynı 2 sn'lik "imza sesi" (henüz yok).
	- **İkilem kartı:** Anlatıcının okuması bitene kadar (+1.5 sn) ekranda kalır; A solda, B sağda (renk ayrımı yok); altta "Yorumlara A ya da B yaz"; ayrı "takip et" kartı yok.
- **Görsel kontrol:** AI hatası (el, göz, eriyen yazı) olan varyant seçilmez.
- **Dışa aktarım:** 1080×1920, 30 fps, MP4 H.264; her platforma filigransız dosya. Her yayında AI etiketi açık; müzik kullanılırsa yalnız telifsiz/lisanslı.
- **Dallanma (karar 2026-11-27, güncelleme 2026-11-29):** Seçim en az sonraki bölümün ilk 10–20 sn'lik seçime bağlı açılışını değiştirir. Stok bölüm üretilmiyor; hikâye daha sürükleyici olacaksa seçim bölümün daha büyük kısmını da değiştirebilir. Seçilmeyen yolun ipucu bilinçli olarak kaybolabilir. Her seçenek bir kazanç + bir kayıp taşır (ayrıntı: `hikaye.md` → "Dallanma noktaları").
- **Bilinçli olarak değiştirilmeyenler (karar 2026-11-27):** ElevenLabs mevcut planla sürer.

## Klasör yapısı
```
hikaye-projesi/
├── .env                  # ELEVENLABS_API_KEY (git'e EKLENMEZ)
├── hikayeler/
│   ├── _sablon/          # yeni hikâye için kopyalanır
│   └── <ad>/             # bir hikâye
│       ├── hikaye.md     # dünya, ton, karakterler, mekânlar, renkler, bölüm sayısı, olay örgüsü
│       ├── durum.json    # kazanan seçimler
│       ├── karakterler/  # referans görseller, stil.png, stil-sahne.png, sesler.json (konuşan → ses ID)
│       └── bolumler/bolum_01/   # senaryo.json, gorseller/, sesler/, video.mp4, kapak.png
├── varliklar/            # ortak: fontlar/ (OFL), ambiyans/ (mekân döngüleri, CC0; tüm hikâyeler)
└── kod/
    ├── hikaye.py         # hikâye klasörünü bulur; hikaye.md'yi okur (karakter, mekân, renk)
    ├── test_veri/        # testlerin uydurma örnek hikâyesi (hikâye klasörü düzeninde)
    ├── senaryo.py        # senaryo.json şemasını doğrular (ileride: claude -p ile üretim)
    ├── gorsel.py         # görsel istekleri + yerleştirme (Gemini uygulaması, elle)
    ├── ses.py            # ElevenLabs (cümle sesleri + kelime zamanlamaları)
    ├── montaj.py         # ffmpeg (zoom, altyazı, seçenek kartı)
    └── kapak.py          # Reels kapağı (seri, bölüm no, başlık, seçilen yol)
```

## Modüller
Hepsi tamam; her biri tek başına çalışır, ayrıntı ve seçenekler dosyanın başındaki açıklamada. Testler `python kod/test_<modül>.py`.
- `hikaye.py`: senaryo yolundan hikâye klasörünü bulur (`hikaye.md`'yi içeren ilk üst klasör); hikâyeye özel her şeyi (karakter ve mekân kimlikleri, görünüş, mekân tarifi, renkler, bölüm sayısı) `hikaye.md`'den okur (`<!-- -->` yorumları okunmaz); kodda hikâyeye özel sabit yok. Testler `kod/test_veri/` altındaki uydurma örnek hikâyeyi kullanır (`HIKAYE_MD`).
- `senaryo.py`: şemayı doğrular, diğer modüller `senaryo_yukle(yol)` kullanır. `python kod/senaryo.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json`
- `gorsel.py`: Gemini istekleri + yerleştirme. `... --durum`
- `ses.py`: ElevenLabs cümle sesleri, kelime zamanlamaları, kart okuması; ses eşlemesi hikâyenin `karakterler/sesler.json`'ı. `... --kuru`
- `montaj.py`: video, altyazı, kanca yazısı, kart, ambiyans, -14 LUFS. `... --sahne 3` → `onizleme.mp4`, tam bölüm → `video.mp4`
- `kapak.py`: Reels kapağı. `ambiyans_hazirla.py`: yeni mekân döngüsü. `kurulum_kontrol.py`, `test_anahtarlar.py`: cihaz kurulumu.
- Orkestrasyon yok (`yeni_bolum.py` kaldırıldı 2026-12-01): adımları Claude sohbetten çalıştırır; kazanan seçim `durum.json`'a sohbette girilir.

Oturum düzeni (ayrıntı: `KULLANIM.md`): **Planlama** = hikâye kararları, **Kod** = pipeline modülleri, **Bölümler** = bölüm başına üretim.
Kullanıcı yeni bir cihazda **"oturum düzenini kur"** derse: `KULLANIM.md` → "Oturum düzeni" bölümündeki adımları uygula.

İlke: Her modül tek başına çalışmalı ve test edilebilmeli. Önce bir bölümü baştan sona çıkaran basit bir sürüm kurulacak, sonra geliştirilecek.

## Notlar
- Anthropic API bilinçli olarak kullanılmıyor (ayrı faturalandığı için). Senaryo Pro aboneliğiyle Claude Code'da yazılır.
- Gerçekçi yapay zekâ içeriği TikTok'ta "AI-generated" olarak etiketlenmeli.
- Ana olay örgüsü önceden planlanır, seçimler ayrıntıları değiştirir. Böylece hikâye dağılmaz.
- Güncel model adlarını ve SDK sürümlerini kodu yazmadan önce resmi dokümanlardan doğrula.
- **Ambiyans:** Döngüler freesound CC0 gerçek kayıtlarından (kredi harcamaz). Tek seferlik efektler (kapı, gerilim vurgusu) ileride ElevenLabs ses efektiyle eklenebilir (kredi harcar; henüz yapılmadı). Ambiyansı olmayan mekânın sahneleri uyarıyla sessiz kalır.
