"""Hikâye klasörünü bulur; hikaye.md'den hikâyeye özel kimlikleri, tarifleri ve renkleri okur.

Pipeline hiçbir hikâyeye bağlı değildir. Her hikâye kendi klasöründedir:
    hikayeler/<ad>/hikaye.md, durum.json, karakterler/ (görseller, sesler.json), bolumler/bolum_NN/
Modüller senaryo yolundan hikâye klasörünü bulur (hikaye.md'yi içeren ilk üst klasör).

Biçim:
    ### <Ad> (<rol>)
    - **Görünüş:** ...                       (görsel prompt'una girer)
    - **Referans:** `karakterler/<kimlik>.png` (karakter kimliği)

    - **Bölüm sayısı:** 8                     (isteğe bağlı; son bölümde seçenek yazılmaz)

    ### Mekânlar
    1. **<Ad>** (`<kimlik>`): tarif          (parantez içi yazar notları prompt'a girmez)

    ### Renk paleti
    - <Mekân adı>: renkler                   (aynı adlı mekânın tarifine eklenir)

    ### Altyazı ve kart renkleri
    - Vurgu: #E8B82D                         (okunan kelime, kart kenarı ve harfleri, saat)
    - Zemin: #0D1020                         (kart ve saat zemini)
"""

import os
import re
from collections import namedtuple
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
HIKAYELER = KOK / "hikayeler"
# Senaryo yolu verilmeden çağrılan doğrulamalar için hikâye (testler örnek hikâyeyi gösterir).
HIKAYE_YOLU = Path(os.environ["HIKAYE_MD"]) if os.environ.get("HIKAYE_MD") else None


class HikayeHatasi(Exception):
    """Kullanıcıya Türkçe gösterilecek hata."""


def hikaye_klasoru(yol):
    """Senaryo (ya da hikâyedeki herhangi bir dosya) yolundan hikâye klasörü."""
    yol = Path(yol).resolve()
    for klasor in (yol, *yol.parents):
        if (klasor / "hikaye.md").is_file():
            return klasor
    raise HikayeHatasi(f"{yol} bir hikâye klasöründe değil (üst klasörlerde hikaye.md yok). "
                       "Beklenen: hikayeler/<ad>/bolumler/bolum_NN/senaryo.json")

Karakter = namedtuple("Karakter", "ad gorunus")


def hikaye_metni(yol=None):
    """hikaye.md metni, yorumlar çıkarılmış (yol: dosya ya da hikâye klasörü); yoksa boş yazı."""
    yol = yol or HIKAYE_YOLU
    if yol is None:
        return ""
    yol = Path(yol)
    if yol.is_dir():
        yol = yol / "hikaye.md"
    if not yol.exists():
        return ""
    # <!-- ... --> yorumları (şablon notları, örnekler) okunmaz.
    return re.sub(r"<!--.*?-->", "", yol.read_text(encoding="utf-8"), flags=re.DOTALL)


def karakter_tarifleri(metin):
    """Karakter bölümlerinden {kimlik: Karakter} sözlüğü.

    Kimlik '- **Referans:** `karakterler/<kimlik>.png`' satırından, görünüş
    '- **Görünüş:**' satırından, ad başlıktaki parantezden önceki kısımdan alınır.
    """
    tarifler = {}
    for bolum in re.split(r"^### ", metin, flags=re.MULTILINE)[1:]:
        baslik = bolum.splitlines()[0]
        kimlik = re.search(r"^- \*\*Referans:\*\*\s*`karakterler/(\w+)\.png`", bolum, flags=re.MULTILINE)
        gorunus = re.search(r"^- \*\*Görünüş:\*\*\s*(.+)$", bolum, flags=re.MULTILINE)
        if kimlik and gorunus:
            ad = baslik.split("(")[0].strip()
            tarifler[kimlik.group(1)] = Karakter(ad, gorunus.group(1).replace("**", "").strip())
    return tarifler


def _bolum_metni(metin, baslik):
    """'### <baslik>' ile başlayan bölümün metni (bir sonraki ##/### başlığına kadar)."""
    eslesme = re.search(rf"^### {re.escape(baslik)}.*?$(.*?)(?=^#{{2,3}} |\Z)",
                        metin, flags=re.MULTILINE | re.DOTALL)
    return eslesme.group(1) if eslesme else ""


_MEKAN_MADDESI = re.compile(r"^\d+\.\s+\*\*(.+?)\*\*\s*\(`(\w+)`\):\s*(.+)$", flags=re.MULTILINE)


def mekan_tarifleri(metin):
    """{mekan kimliği: tarif} sözlüğü (mekân maddesi + aynı adlı renk paleti satırı)."""
    paletler = {ad.strip(): renk.strip() for ad, renk in re.findall(
        r"^- (.+?):\s*(.+)$", _bolum_metni(metin, "Renk paleti"), flags=re.MULTILINE)}
    tarifler = {}
    for ad, kimlik, tarif in _MEKAN_MADDESI.findall(_bolum_metni(metin, "Mekânlar")):
        # Parantez içleri yazar notudur ("(kurgusal)"); prompt'a girmez.
        temiz = re.sub(r"\s*\([^)]*\)", "", tarif.replace("**", "")).strip()
        parcalar = [f"{ad.strip()}: {temiz}"]
        if ad.strip() in paletler:
            parcalar.append(f"Renkler: {paletler[ad.strip()]}")
        tarifler[kimlik] = " ".join(parcalar)
    return tarifler


def karakter_kimlikleri(metin=None):
    return tuple(karakter_tarifleri(hikaye_metni() if metin is None else metin))


def mekan_kimlikleri(metin=None):
    return tuple(mekan_tarifleri(hikaye_metni() if metin is None else metin))


def bolum_sayisi(metin=None):
    """'- **Bölüm sayısı:** N' satırındaki sayı; yazılmamışsa None (üst sınır yok)."""
    eslesme = re.search(r"^- \*\*Bölüm sayısı:\*\*\s*(\d+)", hikaye_metni() if metin is None else metin,
                        flags=re.MULTILINE)
    return int(eslesme.group(1)) if eslesme else None


def _hex_rgb(deger):
    deger = deger.strip().lstrip("#")
    return tuple(int(deger[i:i + 2], 16) for i in (0, 2, 4))


def renkler(metin):
    """'Altyazı ve kart renkleri' bölümünden {"vurgu": (r, g, b), "zemin": (r, g, b)}.

    Yazılmayan renk sözlükte olmaz; montaj o renk için varsayılanı (kod/montaj.py) kullanır.
    """
    sonuc = {}
    bolum = _bolum_metni(metin, "Altyazı ve kart renkleri")
    for ad, anahtar in (("Vurgu", "vurgu"), ("Zemin", "zemin")):
        eslesme = re.search(rf"^- {ad}:\s*(#[0-9A-Fa-f]{{6}})\b", bolum, flags=re.MULTILINE)
        if eslesme:
            sonuc[anahtar] = _hex_rgb(eslesme.group(1))
    return sonuc
