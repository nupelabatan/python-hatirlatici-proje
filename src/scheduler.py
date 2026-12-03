from datetime import datetime
from database import VeritabaniYoneticisi


class HatirlaticiZamanlayici:

    def __init__(self):
        self.veritabani = VeritabaniYoneticisi()

    def hatirlaticilari_kontrol_et(self):
        simdi = datetime.now()

        gorevler = self.veritabani.bekleyen_gorevleri_getir()

        for gorev_id, gorev_metni, tarih_saat in gorevler:

            gorev_zamani = datetime.strptime(
                tarih_saat, "%Y-%m-%d %H:%M:%S"
            )

            if gorev_zamani <= simdi:
                print("HATIRLATMA:", gorev_metni)

                self.veritabani.gorev_tamamla(gorev_id)
