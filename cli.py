from core.database import VeritabaniYoneticisi
from core.parser import metin_analiz
from core.validator import gorev_kontrol
from core.scheduler import HatirlaticiZamanlayici


def menu():
    db = VeritabaniYoneticisi()
    zamanlayici = HatirlaticiZamanlayici(db)

    while True:
        print("\nAKILLI HATIRLATICI ASİSTANI")
        print("1. Hatırlatıcı oluştur")
        print("2. Bekleyen görevleri listele")
        print("3. Hatırlatmaları kontrol et")
        print("4. Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            metin = input("Hatırlatma metniniz: ")
            sonuc = metin_analiz(metin)

            if sonuc is None:
                print("Tarih veya saat algılanamadı.")
                continue

            gecerli, mesaj = gorev_kontrol(
                sonuc["gorev_metni"],
                sonuc["tarih_saat"]
            )

            if gecerli:
                db.gorev_ekle(
                    sonuc["gorev_metni"],
                    sonuc["tarih_saat"]
                )
                print("Hatırlatıcı kaydedildi.")
            else:
                print(mesaj)

        elif secim == "2":
            for gorev in db.bekleyen_gorevleri_getir():
                print(gorev)

        elif secim == "3":
            zamanlayici.hatirlaticilari_kontrol_et()

        elif secim == "4":
            print("Program kapatılıyor.")
            break

        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    menu()
