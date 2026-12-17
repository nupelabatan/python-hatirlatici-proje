import re
from datetime import datetime, timedelta


def metin_analiz(metin):
    metin = metin.strip()

    if not metin:
        return None

    simdi = datetime.now()
    tarih = simdi

    # Göreli zaman ifadeleri
    goreli_zaman = re.search(
        r"\b(\d+)\s*(dakika|saat)\s+sonra\b",
        metin,
        re.IGNORECASE
    )

    if goreli_zaman:
        miktar = int(goreli_zaman.group(1))
        birim = goreli_zaman.group(2).lower()

        if miktar <= 0:
            return None

        try:
            if birim == "dakika":
                tarih = simdi + timedelta(minutes=miktar)
            else:
                tarih = simdi + timedelta(hours=miktar)
        except OverflowError:
            return None

        gorev = (
            metin[:goreli_zaman.start()]
            + metin[goreli_zaman.end():]
        )

        return {
            "gorev_metni": " ".join(gorev.split()),
            "tarih_saat": tarih.strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

    # Belirli tarih ifadeleri
    tarih_bilgisi = re.search(
        r"\b(\d{1,2})([./])(\d{1,2})\2(\d{4})\b",
        metin
    )

    if tarih_bilgisi:
        gun = int(tarih_bilgisi.group(1))
        ay = int(tarih_bilgisi.group(3))
        yil = int(tarih_bilgisi.group(4))

        try:
            tarih = datetime(yil, ay, gun)
        except ValueError:
            return None

        metin = (
            metin[:tarih_bilgisi.start()]
            + metin[tarih_bilgisi.end():]
        )

    else:
        gun_bilgisi = re.search(
            r"\b(öbür gün|yarın|bugün)\b",
            metin,
            re.IGNORECASE
        )

        if gun_bilgisi is None:
            return None

        gun_ifadesi = gun_bilgisi.group(1).lower()

        if gun_ifadesi == "öbür gün":
            tarih += timedelta(days=2)

        elif gun_ifadesi == "yarın":
            tarih += timedelta(days=1)

        metin = (
            metin[:gun_bilgisi.start()]
            + metin[gun_bilgisi.end():]
        )

    # Saat ve dakika analizi
    saat_bilgisi = re.search(
        r"\b(?:saat\s+)?([01]?\d|2[0-3])[:.]([0-5]\d)\b",
        metin,
        re.IGNORECASE
    )

    if saat_bilgisi is None:
        return None

    saat = int(saat_bilgisi.group(1))
    dakika = int(saat_bilgisi.group(2))

    tarih = tarih.replace(
        hour=saat,
        minute=dakika,
        second=0,
        microsecond=0
    )

    # Görev metninin temizlenmesi
    gorev = (
        metin[:saat_bilgisi.start()]
        + metin[saat_bilgisi.end():]
    )

    gorev = " ".join(gorev.split())

    return {
        "gorev_metni": gorev,
        "tarih_saat": tarih.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }
