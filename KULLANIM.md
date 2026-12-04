# Kullanım rehberi (kopya kâğıdı)

## Altın kural
**Karar alındıysa dosyaya yazılır.** Sohbetler geçicidir, dosyalar kalıcıdır.

| Ne oldu? | Nereye yazılır? |
|---|---|
| Hikâye kararı (tür, karakter, olay örgüsü) | `hikayeler/<ad>/hikaye.md` |
| Yol haritasında bir adım bitti | `CLAUDE.md` |
| Bölüm yayınlandı, kazanan seçim belli oldu | `hikayeler/<ad>/durum.json` |
| Aklına bir fikir geldi | `fikirler.md` |

## Yeni hikâye başlatma
- [ ] `hikayeler/_sablon/` klasörünü `hikayeler/<ad>/` olarak kopyala (ad: küçük harf, boşluksuz, ör. `gece-vardiyasi`)
- [ ] `hikaye.md`'yi doldur: seri adı, bölüm sayısı, mekânlar (`kimlik`), karakterler (`Referans:` satırı kimliği verir), renkler
- [ ] Karakter sayfaları ve stil örnekleri `gorsel.py --karakter` / `--stil-sahne` ile; sesler `karakterler/sesler.json`'a

## Nerede ne yapılır?

| Yer | Ne için | Ne için DEĞİL |
|---|---|---|
| **Claude Code → Hikâye · Planlama** | Hikâyenin genel hatları: dünya, karakterler, olay örgüsü, dallanmalar → `hikaye.md`. Başta yoğun, sonra ara ara. | Kod yazmak |
| **Claude Code → Hikâye · Kod** | Pipeline modüllerini yazmak. Yol haritası adımı başına 1 oturum. | Hikâye kararı vermek |
| **Claude Code → Hikâye · Bölümler** | Bölüm üretmek. Bölüm başına 1 oturum. | Kod değiştirmek (küçük düzeltme hariç) |
| **claude.ai → "Hikâye Projesi"** | Telefonda ve yolda beyin fırtınası | Karar saklamak (kararı buraya taşı) |
| **VS Code** | Senaryoyu (`senaryo.json`) okumak ve düzenlemek | — |
| **Terminal** | `python kod/...` komutları | — |
| **Apple Notlar** | Anlık fikir. Haftada bir `fikirler.md`'ye aktar. | — |

## Yeni oturum açarken
1. Klasör: **`hikaye is`** seçili olsun (yoksa Claude projeyi tanımaz).
2. Başlık ver: `Hikâye planı`, `Adım 2: gorsel.py` veya `Bölüm 03`.
3. Doğru bölüme sürükle (Planlama / Kod / Bölümler).
4. İlk mesajı net yaz: "Hikâyeyi planlayalım" / "Adım 2'ye başla" / "B kazandı, Bölüm 3'ün senaryosunu yaz".
5. İş bitince: dosyalar güncellendi mi? commit atıldı mı? → oturumu **arşivle**.

Konu değişirse aynı sohbette devam etme, yeni oturum aç.

## Hikâye planlama
- [ ] Yeni oturum (Planlama): "Hikâyeyi planlayalım"
- [ ] Tür → dünya → karakterler → ana olay örgüsü → dallanma noktaları
- [ ] Her karar `hikaye.md`'ye yazıldı mı?
- [ ] Commit, oturumu arşivle
- Sonra: hafta sonu `fikirler.md` gözden geçirmesi de burada yapılır.

## Kod adımı (Faz A)
- [ ] Yeni oturum: "Adım N'e başla"
- [ ] Birlikte tasarla, kodu yaz
- [ ] Gerçek veriyle tek başına test et
- [ ] `CLAUDE.md` → "Modüller" satırını güncelle
- [ ] Commit
- [ ] Oturumu arşivle

## Bölüm üretimi (Faz B, ~20–40 dk)
- [ ] Oylama bitti → yeni oturum "Bölüm N"
- [ ] "X kazandı, durum.json'a işle ve Bölüm N'in senaryosunu yaz"
- [ ] Önceki bölümün oy sonucu açılışa eklensin mi? Karar ver
- [ ] Senaryoyu VS Code'da oku ve düzelt (kurallar: `CLAUDE.md` → Senaryo yazım kuralları, `hikaye.md`)
- [ ] Karakter referansı eksikse: `python kod/gorsel.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json --karakter <kimlik>` → Gemini uygulamasında üret → `--yerlestir <kimlik>`. Var olan sayfayı stile uydurmak için de aynı komut: eski çizim kimlik, `stil.png` tarz olarak eklenir, sonra `--yerlestir <kimlik> --yeniden`. Kişisiz sahne örneği: `--stil-sahne` → `--yerlestir stil-sahne --yeniden`
- [ ] `python kod/gorsel.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json` → `gorseller/istekler.md`'deki her sahne için Gemini uygulamasında bir görsel üret, indir → `--yerlestir <sahne no>` (dosya verilmezse İndirilenler'deki en yeni görseli önerir). Gerektiğinde alternatif dosyaları aynı komuta ekleyebilirsin.
- [ ] `--durum` ile eksik sahne kalmadığını kontrol et
- [ ] Yeni bir karakter ilk kez konuşacaksa: önce kısa bir dinleme denemesiyle ses seç, hikâyenin `karakterler/sesler.json`'ına ekle
- [ ] `python kod/ses.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json --kuru` → kaç karakter harcanacak, kota yetiyor mu?
- [ ] `python kod/ses.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json` → onayla (e), sesleri dinle; beğenmediğin cümle için `--cumle S.C` (ör. `--cumle 3.2`), kart okuması için `--kart`
- [ ] `python kod/montaj.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json --sahne 3` → tek sahne önizlemesi (`onizleme.mp4`); beğenmediğin görsel için `--varyant 3=b`
- [ ] `python kod/montaj.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json --varyant 3=b,5=c` → tam bölüm (`video.mp4`). Önce `--kuru` ile süreyi gör.
- [ ] Yeni bir mekân ilk kez geçiyorsa (ör. `orman`): freesound'da CC0 kayıt bul → `python kod/ambiyans_hazirla.py kaynak.mp3 orman --bas <sn> --sure 100` → `varliklar/ambiyans/KAYNAKLAR.md`'ye ekle
- [ ] `python kod/kapak.py hikayeler/<ad>/bolumler/bolum_NN/senaryo.json` → `kapak.png` (arka plan için `--gorsel 4=b`)
- [ ] Videoyu telefonda izle
- [ ] Yükle: **AI etiketi** + anket
- [ ] `hikayeler/` klasörünü yedekle (iCloud / harici disk)
- [ ] Oturumu arşivle

## Sık kullanılan komutlar
```bash
cd ~/Desktop/hikaye                       # proje klasörü
.venv/bin/python kod/kurulum_kontrol.py   # bu cihazın kurulumu eksiksiz mi?
.venv/bin/python kod/test_anahtarlar.py   # anahtarlar + kalan ElevenLabs karakteri
git status                                 # neler değişti?
```

## Cihaz değiştirirken
- **Kalkmadan önce:** commit + push (Claude'a "gönder" de).
- **Oturunca:** `git pull`.
- İki cihazda aynı anda değişiklik yapma.
- `.env` git'te yoktur: anahtarlar şifre yöneticisinde (Apple Şifreler) dursun.
- Stil örnekleri: `karakterler/stil.png` (karakter sayfası ve seçim kartı tarzı) ve `karakterler/stil-sahne.png` (kişisiz boş mekân; sahne derinliği ve ışık; `--stil-sahne <mekan>` ile istenir). Varsa isteklerde otomatik listelenir; yeni hikâye için yeniden üretilir.
- Bölüm sesleri (`hikayeler/*/bolumler/*/sesler/`, ~2 MB/bölüm) git'e girer: diğer cihazda `git pull` yeter, yeniden seslendirmek (kredi) gerekmez.
- Diğer üretilen medya (görseller, video) git'te yoktur: iCloud Drive'daki `hikaye-medya` klasörüne yedekle. Proje klasörünün tamamını iCloud'a koyma.

## Windows'ta ilk kurulum (bir kez)
PowerShell'de, sırayla:
```powershell
winget install Git.Git GitHub.cli astral-sh.uv Gyan.FFmpeg Microsoft.VisualStudioCode
```
Terminali kapatıp aç (PATH yenilensin), sonra:
```powershell
gh auth login
gh repo clone EmreUnver-Seng/hikaye "$HOME\Desktop\hikaye"
cd "$HOME\Desktop\hikaye"
uv venv --python 3.12
uv pip install -r requirements.txt
[Environment]::SetEnvironmentVariable("PYTHONUTF8", "1", "User")
```
- `.env` dosyasını oluştur: `.env.example`'ı kopyala, anahtarları şifre yöneticisinden yapıştır.
- Git kimliği (depo klasöründe): `git config user.name "Emre"` ve `git config user.email "255063380+EmreUnver-Seng@users.noreply.github.com"`
- Kurulum kontrolü: `.venv\Scripts\python kod\kurulum_kontrol.py` → çıktıyı Claude'a yapıştır.
- Anahtar kontrolü: `.venv\Scripts\python kod\test_anahtarlar.py`
- Claude masaüstü uygulamasını kur, Code sekmesinde bu klasörü aç ve Claude'a **"oturum düzenini kur"** de (ayrıntı aşağıda).

## Oturum düzeni (yeni cihazda Claude kurar)
Kullanıcı **"oturum düzenini kur"** dediğinde Claude, Claude masaüstü uygulamasının Code sekmesinde şunları yapar:

1. Kenar çubuğundaki bölümleri listeler. Aşağıdakilerden eksik olanları, **adı birebir aynı** olacak şekilde ve bu sırayla oluşturur (var olanı tekrar oluşturmaz):
   | Sıra | Bölüm adı | İçine giren oturumlar |
   |---|---|---|
   | 1 | `Hikâye · Planlama` | Hikâye kararları → `hikaye.md` |
   | 2 | `Hikâye · Kod` | Yol haritası adımları (pipeline modülleri) |
   | 3 | `Hikâye · Bölümler` | Bölüm başına üretim oturumu |
2. İçinde bulunduğu oturumu `Hikâye · Kod` bölümüne taşır ve adını `Kurulum: <cihaz adı>` yapar (ör. `Kurulum: Windows`).
3. Bu projeye ait olmayan oturumlara ve uygulama ayarlarına **dokunmaz**.
4. `kod/kurulum_kontrol.py`'yi çalıştırır, sorun varsa kullanıcıya çözümünü söyler.
5. Yaptıklarını kısaca raporlar ve sıradaki adımı (`CLAUDE.md` → yol haritası) söyler.

Oturum adları için kalıp: `Hikâye planı`, `Adım N: <modül>`, `Bölüm NN`.

**Mac ↔ Windows farkı:** Python yolu Mac'te `.venv/bin/python`, Windows'ta `.venv\Scripts\python`.

## Limitler
- **Pro:** Claude Code ve claude.ai aynı limiti paylaşır (yaklaşık 5 saatte bir yenilenir). Kodlama ile üretimi aynı pencereye yığma.
- **ElevenLabs (ücretsiz):** ayda 10.000 karakter ≈ 5–8 bölüm. Ay ortasında kontrol et.
- **Gizli:** `.env` git'e girmez, anahtarları kimseyle paylaşma.
