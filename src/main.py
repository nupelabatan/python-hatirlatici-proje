
import tkinter as tk
from tkinter import messagebox, ttk

from database import VeritabaniYoneticisi
from parser import metin_analiz
from validator import gorev_kontrol
from gui import ArayuzYoneticisi
from scheduler import HatirlaticiZamanlayici


class AkilliHatirlaticiUygulamasi:

    def __init__(self):
        self.db = VeritabaniYoneticisi()
        self.zamanlayici = HatirlaticiZamanlayici(self.db)

        self.root = tk.Tk()
        self.root.title("Akıllı Hatırlatıcı Asistanı")
        self.root.geometry("750x500")

        tk.Label(
            self.root,
            text="Akıllı Hatırlatıcı Asistanı",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tk.Label(
            self.root,
            text="Hatırlatma metninizi yazınız:"
        ).pack()

        self.metin_alani = tk.Entry(
            self.root,
            width=60,
            font=("Arial", 12)
        )
        self.metin_alani.pack(pady=15)

        tk.Button(
            self.root,
            text="Hatırlatıcı Oluştur",
            command=self.cumleyi_isle
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Bekleyen Hatırlatıcılar",
            font=("Arial", 14, "bold")
        ).pack(pady=15)

        self.gorev_listesi = ttk.Treeview(
            self.root,
            columns=("id", "gorev", "zaman"),
            show="headings",
            height=8
        )

        self.gorev_listesi.heading("id", text="ID")
        self.gorev_listesi.heading("gorev", text="Görev")
        self.gorev_listesi.heading("zaman", text="Tarih ve Saat")

        self.gorev_listesi.column("id", width=50)
        self.gorev_listesi.column("gorev", width=350)
        self.gorev_listesi.column("zaman", width=200)

        self.gorev_listesi.pack(
            padx=20, pady=10, fill="both", expand=True
        )

        self.gorevleri_listele()

    def gorevleri_listele(self):
        for kayit in self.gorev_listesi.get_children():
            self.gorev_listesi.delete(kayit)

        for gorev in self.db.bekleyen_gorevleri_getir():
            self.gorev_listesi.insert(
                "", tk.END, values=gorev
            )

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
            self.gorevleri_listele()

            messagebox.showinfo(
                "Başarılı",
                "Hatırlatıcı kaydedildi.",
                parent=self.root
            )

    def zamanlayici_dongusu(self):
        try:
            gorevler = (
                self.zamanlayici.zamani_gelen_gorevleri_getir()
            )

            for g_id, g_metin, g_zaman in gorevler:
                ArayuzYoneticisi.hatirlatma_bildirimi_goster(
                    g_metin, g_zaman
                )
                self.db.gorev_tamamla(g_id)

            self.gorevleri_listele()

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
