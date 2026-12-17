from datetime import datetime, timedelta
from core.parser import metin_analiz


def test_yarin_ayristirma():
    sonuc = metin_analiz("Yarın saat 14:00 ders çalış")

    assert sonuc is not None
    assert sonuc["gorev_metni"] == "ders çalış"
    assert "14:00:00" in sonuc["tarih_saat"]


def test_dakika_ayristirma():
    sonuc = metin_analiz("30 dakika sonra kitap oku")

    assert sonuc is not None
    assert sonuc["gorev_metni"] == "kitap oku"

    beklenen = datetime.now() + timedelta(minutes=30)
    gercek = datetime.fromisoformat(sonuc["tarih_saat"])

    assert abs((gercek - beklenen).total_seconds()) < 5


def test_saat_ayristirma():
    sonuc = metin_analiz("2 saat sonra ders çalış")

    assert sonuc is not None
    assert sonuc["gorev_metni"] == "ders çalış"


def test_belirli_tarih_ayristirma():
    sonuc = metin_analiz(
        "24.12.2026 saat 10:00 ödevi teslim et"
    )

    assert sonuc is not None
    assert sonuc["tarih_saat"] == "2026-12-24 10:00:00"


def test_gecersiz_metin():
    sonuc = metin_analiz(
        "Sadece normal bir cümle yazıyorum"
    )

    assert sonuc is None


def test_bos_metin():
    assert metin_analiz("") is None


def test_gecersiz_tarih():
    sonuc = metin_analiz(
        "31.02.2026 saat 10:00 ders çalış"
    )

    assert sonuc is None


def test_gecersiz_saat():
    sonuc = metin_analiz(
        "Yarın saat 25:00 ders çalış"
    )

    assert sonuc is None
