from datetime import datetime


def gorev_kontrol(gorev_metni, tarih_saat):
    if not gorev_metni.strip():
        return False, "Görev metni boş olamaz."

    try:
        tarih = datetime.strptime(
            tarih_saat, "%Y-%m-%d %H:%M:%S"
        )
    except ValueError:
        return False, "Tarih veya saat formatı geçersiz."

    if tarih <= datetime.now():
        return False, "Geçmiş bir tarihe hatırlatıcı eklenemez."

    return True, "Görev bilgileri geçerli."
