import re
from datetime import datetime, timedelta


def metin_analiz(metin):
    metin = metin.strip()
    bugun = datetime.now()
    tarih = bugun

    if "öbür gün" in metin.lower():
        tarih += timedelta(days=2)
    elif "yarın" in metin.lower():
        tarih += timedelta(days=1)
    elif "bugün" not in metin.lower():
        return None

    saat_bilgisi = re.search(
        r"\b([01]?\d|2[0-3])[:.]([0-5]\d)\b",
        metin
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

    gorev = re.sub(
        r"öbür gün|yarın|bugün|saat",
        "",
        metin,
        flags=re.IGNORECASE
    )

    gorev = gorev.replace(saat_bilgisi.group(0), "")

    return {
        "gorev_metni": gorev.strip(),
        "tarih_saat": tarih.strftime("%Y-%m-%d %H:%M:%S")
    }
