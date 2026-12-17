from datetime import datetime
from core.database import VeritabaniYoneticisi


class HatirlaticiZamanlayici:

    def __init__(self, veritabani=None):
        self.veritabani = (
            veritabani or VeritabaniYoneticisi()
        )

    def zamani_gelen_gorevleri_getir(self):
        simdi = datetime.now()
        gorevler = self.veritabani.bekleyen_gorevleri_getir()
        zamani_gelenler = []

        for gorev_id, gorev_metni, tarih_saat in gorevler:
            try:
                gorev_zamani = datetime.fromisoformat(
                    tarih_saat
                )

                if gorev_zamani <= simdi:
                    zamani_gelenler.append(
                        (gorev_id, gorev_metni, tarih_saat)
                    )

            except ValueError:
                print(f"Geçersiz tarih: {tarih_saat}")

        return zamani_gelenler

    def hatirlaticilari_kontrol_et(self):
        for gorev_id, gorev_metni, tarih_saat in (
            self.zamani_gelen_gorevleri_getir()
        ):
            print("HATIRLATMA:", gorev_metni)
            self.veritabani.gorev_tamamla(gorev_id)
