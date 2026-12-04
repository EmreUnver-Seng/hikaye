"""hikaye.py testleri: hikâye klasörü bulma, tarifler, renkler, tema.

Çalıştır: python kod/test_hikaye.py
"""

import sys
import tempfile
from pathlib import Path

KOD = Path(__file__).resolve().parent
sys.path.insert(0, str(KOD))

import hikaye  # noqa: E402
import montaj  # noqa: E402
from gorsel import _senaryo_komutu  # noqa: E402
from hikaye import HikayeHatasi, hikaye_klasoru, hikaye_metni, renkler  # noqa: E402

ORNEK = KOD / "test_veri"


def test_klasor_senaryodan_bulunur():
    assert hikaye_klasoru(ORNEK / "bolumler" / "bolum_01" / "senaryo.json") == ORNEK
    assert hikaye_klasoru(ORNEK) == ORNEK
    assert hikaye_metni(ORNEK).startswith("# Örnek Seri")


def test_klasor_disinda_hata():
    with tempfile.TemporaryDirectory() as d:
        try:
            hikaye_klasoru(Path(d) / "senaryo.json")
        except HikayeHatasi as e:
            assert "hikaye.md" in str(e)
        else:
            raise AssertionError("HikayeHatasi fırlatılmadı")


def test_sablon_gecerli_hikaye_klasoru():
    sablon = hikaye.HIKAYELER / "_sablon"
    assert hikaye_klasoru(sablon / "bolumler") == sablon
    assert hikaye.karakter_kimlikleri(hikaye_metni(sablon)) == ()
    assert renkler(hikaye_metni(sablon)) == {}  # şablondaki örnek renkler yorum içinde


def test_bolum_sayisi():
    assert hikaye.bolum_sayisi(hikaye_metni(ORNEK)) == 8
    assert hikaye.bolum_sayisi("# X\n") is None


def test_renkler():
    metin = "### Altyazı ve kart renkleri\n- Vurgu: #FF0080\n- Zemin: #102030\n\n## Sonra\n- Vurgu: #000000\n"
    assert renkler(metin) == {"vurgu": (255, 0, 128), "zemin": (16, 32, 48)}, renkler(metin)
    assert renkler("### Altyazı ve kart renkleri\n- Vurgu: #00FF00\n") == {"vurgu": (0, 255, 0)}


def test_tema_uygula():
    eski = (montaj.VURGU, montaj.KART_VURGU_RGB, montaj.KART_ZEMIN, montaj.SAAT_ZEMIN)
    try:
        montaj.tema_uygula({"vurgu": (255, 0, 128), "zemin": (16, 32, 48)})
        assert montaj.VURGU == "&H008000FF&", montaj.VURGU  # ASS: &HAABBGGRR
        assert montaj.KART_VURGU_RGB == montaj.SAAT_MUREKKEP == (255, 0, 128)
        assert montaj.KART_ZEMIN[0] == (16, 32, 48) and montaj.KART_ZEMIN[1] == eski[2][1]
        assert "255" in montaj.kutu_filtresi(10, 10, 2, montaj.KART_ZEMIN, kenar=2)
        montaj.tema_uygula({})
        assert montaj.VURGU == "&H008000FF&"  # verilmeyen renk değişmez
    finally:
        montaj.VURGU, montaj.KART_VURGU_RGB, montaj.KART_ZEMIN, montaj.SAAT_ZEMIN = eski
        montaj.SAAT_MUREKKEP = eski[1]


def test_senaryo_komutu_hikaye_yolu():
    veri = {"bolum": 3}
    assert _senaryo_komutu(veri) == "python kod/gorsel.py bolumler/bolum_03/senaryo.json"
    assert _senaryo_komutu(veri, hikaye.HIKAYELER / "gece") == \
        "python kod/gorsel.py hikayeler/gece/bolumler/bolum_03/senaryo.json"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    testler = [f for ad, f in sorted(globals().items()) if ad.startswith("test_")]
    for f in testler:
        f()
        print(f"✓ {f.__name__}")
    print(f"Tüm testler geçti ({len(testler)}).")
