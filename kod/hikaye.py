"""hikaye.md'den hikâyeye özel kimlikleri ve tarifleri okur.

Pipeline hiçbir hikâyeye bağlı değildir: karakterler ve mekânlar yalnızca hikaye.md'den gelir.

Biçim:
    ### <Ad> (<rol>)
    - **Görünüş:** ...                       (görsel prompt'una girer)
    - **Referans:** `karakterler/<kimlik>.png` (karakter kimliği)

    - **Bölüm sayısı:** 8                     (isteğe bağlı; son bölümde seçenek yazılmaz)

    ### Mekânlar
    1. **<Ad>** (`<kimlik>`): tarif          (parantez içi yazar notları prompt'a girmez)

    ### Renk paleti
    - <Mekân adı>: renkler                   (aynı adlı mekânın tarifine eklenir)
"""

import os
import re
from collections import namedtuple
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
# HIKAYE_MD ortam değişkeni başka bir dosya gösterebilir (testler örnek hikâye kullanır).
HIKAYE_YOLU = Path(os.environ.get("HIKAYE_MD") or KOK / "hikaye.md")

Karakter = namedtuple("Karakter", "ad gorunus")


def hikaye_metni(yol=None):
    """hikaye.md metni; dosya yoksa boş yazı."""
    yol = Path(yol or HIKAYE_YOLU)
    return yol.read_text(encoding="utf-8") if yol.exists() else ""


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
