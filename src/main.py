import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from database import VeritabaniYoneticisi
from parser import metin_analiz
from validator import gorev_kontrol
from gui import ArayuzYoneticisi


class AkilliHatirlaticiUygulamasi:

    def __init__(self):
        self.db = VeritabaniYoneticisi()

        self.root = tk.Tk()
        self.root.title("Akıllı Hatırlatıcı Asistanı")
        self.root.geometry("600x400")

        tk.Label(
            self.root,
            text="Akıllı Hatırlatıcı Asistanı",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        tk.Label(
            self.root,
            text="Hatırlatma metninizi yazınız:"
        ).pack()

        self.metin_alani = tk.Entry(
            self.root,
            width=55,
            font=("Arial", 12)
        )
        self.metin_alani.pack(pady=15)

        tk.Button(
            self.root,
            text="Hatırlatıcı Oluştur",
            command=self.cumleyi_isle
        ).pack(pady=10)

    def cumleyi_isle(self):
        metin = self.metin_alani.get()
        sonuc = metin_analiz(metin)

        if sonuc is None:
            messagebox.showwarning(
                "Uyarı",
                "Tarih veya saat algılanamadı.",
                parent=self.root
            )
            return

        gorev = sonuc["gorev_metni"]
        zaman = sonuc["tarih_saat"]

        gecerli, mesaj = gorev_kontrol(gorev, zaman)

        if not gecerli:
            messagebox.showwarning(
                "Uyarı", mesaj, parent=self.root
            )
            return

        onay = ArayuzYoneticisi.onay_penceresi_goster(
            gorev, zaman
        )

        if onay:
            self.db.gorev_ekle(gorev, zaman)
            self.metin_alani.delete(0, tk.END)

            messagebox.showinfo(
                "Başarılı",
                "Hatırlatıcı kaydedildi.",
                parent=self.root
            )

    def zamanlayici_dongusu(self):
        try:
            simdi = datetime.now()
            gorevler = self.db.bekleyen_gorevleri_getir()

            for g_id, g_metin, g_zaman in gorevler:

                gorev_zamani = datetime.fromisoformat(
                    g_zaman
                )

                if gorev_zamani <= simdi:
                    ArayuzYoneticisi.hatirlatma_bildirimi_goster(
                        g_metin, g_zaman
                    )
                    self.db.gorev_tamamla(g_id)

        finally:
            self.root.after(
                20000, self.zamanlayici_dongusu
            )

    def baslat(self):
        self.root.after(
            1000, self.zamanlayici_dongusu
        )
        self.root.mainloop()


if __name__ == "__main__":
    uygulama = AkilliHatirlaticiUygulamasi()
    uygulama.baslat()
