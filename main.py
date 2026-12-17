import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

from core.database import VeritabaniYoneticisi
from core.parser import metin_analiz
from core.validator import gorev_kontrol
from src.gui import ArayuzYoneticisi
from core.scheduler import HatirlaticiZamanlayici


class AkilliHatirlaticiUygulamasi:

    def __init__(self):
        self.db = VeritabaniYoneticisi()
        self.zamanlayici = HatirlaticiZamanlayici(self.db)
        self.zamanlayici_id = None
        self.calisiyor = True

        self.root = tk.Tk()
        self.root.title("Akıllı Hatırlatıcı Asistanı")
        self.root.geometry("900x650")
        self.root.minsize(750, 550)
        self.root.configure(bg="#F1F5F9")

        self.root.protocol(
            "WM_DELETE_WINDOW", self.uygulamayi_kapat
        )

        stil = ttk.Style()
        stil.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10)
        )

        stil.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        # Başlık alanı
        baslik_alani = tk.Frame(
            self.root, bg="#1E293B"
        )

        baslik_alani.pack(fill="x")

        tk.Label(
            baslik_alani,
            text="AKILLI HATIRLATICI",
            font=("Arial", 22, "bold"),
            bg="#1E293B",
            fg="white"
        ).pack(pady=(15, 5))

        tk.Label(
            baslik_alani,
            text="Kişisel görev ve zaman yönetimi asistanı",
            font=("Arial", 11),
            bg="#1E293B",
            fg="#CBD5E1"
        ).pack(pady=(0, 15))

        # Hatırlatma giriş alanı
        giris_alani = tk.Frame(
            self.root, bg="#F1F5F9"
        )

        giris_alani.pack(
            fill="x", padx=25, pady=10
        )

        tk.Label(
            giris_alani,
            text="Yeni hatırlatma oluştur",
            font=("Arial", 13, "bold"),
            bg="#F1F5F9",
            fg="#1E293B"
        ).pack(anchor="w")

        self.metin_alani = tk.Entry(
            giris_alani,
            font=("Arial", 12)
        )

        self.metin_alani.pack(
            fill="x", ipady=8, pady=10
        )

        self.metin_alani.bind(
            "<Return>",
            lambda event: self.cumleyi_isle()
        )

        tk.Label(
            giris_alani,
            text=(
                "Örnek: Yarın saat 14:00 ders çalış\n"
                "Örnek: 30 dakika sonra kitap oku\n"
                "Örnek: 24.12.2026 saat 10:00 ödevi teslim et"
            ),
            justify="left",
            bg="#F1F5F9",
            fg="#64748B",
            font=("Arial", 10)
        ).pack(anchor="w")

        tk.Button(
            giris_alani,
            text="Hatırlatıcı Oluştur",
            command=self.cumleyi_isle,
            bg="#2563EB",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(anchor="w", pady=10)

        # Durum çubuğu
        self.durum_metni = tk.StringVar()

        tk.Label(
            self.root,
            textvariable=self.durum_metni,
            bg="#1E293B",
            fg="white",
            anchor="w",
            padx=15,
            pady=10
        ).pack(fill="x", side="bottom")

        # İşlem butonları
        buton_alani = tk.Frame(
            self.root, bg="#F1F5F9"
        )

        buton_alani.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=10
        )

        tk.Button(
            buton_alani,
            text="Seçili Görevi Sil",
            command=self.gorev_sil,
            bg="#DC2626",
            fg="white",
            relief="flat",
            padx=12,
            pady=7
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            buton_alani,
            text="Listeyi Yenile",
            command=self.gorevleri_listele,
            padx=12,
            pady=7
        ).pack(side="left")

        # Görev sekmeleri
        self.sekmeler = ttk.Notebook(self.root)

        self.sekmeler.pack(
            padx=25,
            pady=5,
            fill="both",
            expand=True
        )

        bekleyen_sekme = ttk.Frame(self.sekmeler)
        tamamlanan_sekme = ttk.Frame(self.sekmeler)

        self.sekmeler.add(
            bekleyen_sekme,
            text="Bekleyen Hatırlatıcılar"
        )

        self.sekmeler.add(
            tamamlanan_sekme,
            text="Tamamlanan Hatırlatıcılar"
        )

        self.gorev_listesi = self.tablo_olustur(
            bekleyen_sekme
        )

        self.tamamlanan_listesi = self.tablo_olustur(
            tamamlanan_sekme
        )

        self.gorevleri_listele()
        self.metin_alani.focus_set()

    def tablo_olustur(self, parent):
        tablo = ttk.Treeview(
            parent,
            columns=("id", "gorev", "zaman"),
            show="headings",
            selectmode="browse",
            height=8
        )

        tablo.heading("id", text="ID")
        tablo.heading("gorev", text="Görev")
        tablo.heading("zaman", text="Tarih ve Saat")

        tablo.column(
            "id", width=50, anchor="center"
        )

        tablo.column("gorev", width=400)

        tablo.column(
            "zaman", width=200, anchor="center"
        )

        kaydirma = ttk.Scrollbar(
            parent,
            orient="vertical",
            command=tablo.yview
        )

        tablo.configure(
            yscrollcommand=kaydirma.set
        )

        kaydirma.pack(side="right", fill="y")

        tablo.pack(
            side="left", fill="both", expand=True
        )

        return tablo

    def gorevleri_listele(self):
        try:
            bekleyenler = (
                self.db.bekleyen_gorevleri_getir()
            )

            tamamlananlar = (
                self.db.tamamlanan_gorevleri_getir()
            )

            for tablo in (
                self.gorev_listesi,
                self.tamamlanan_listesi
            ):
                for kayit in tablo.get_children():
                    tablo.delete(kayit)

            for gorev in bekleyenler:
                self.gorev_listesi.insert(
                    "", tk.END, values=gorev
                )

            for gorev in tamamlananlar:
                self.tamamlanan_listesi.insert(
                    "", tk.END, values=gorev
                )

            self.durum_metni.set(
                f"Bekleyen: {len(bekleyenler)}"
                f"  |  Tamamlanan: {len(tamamlananlar)}"
                f"  |  Sistem aktif"
            )

        except sqlite3.Error as hata:
            messagebox.showerror(
                "Veritabanı Hatası",
                str(hata),
                parent=self.root
            )

    def cumleyi_isle(self):
        metin = self.metin_alani.get()
        sonuc = metin_analiz(metin)

        if sonuc is None:
            messagebox.showwarning(
                "Uyarı",
                "Geçerli bir tarih veya saat algılanamadı.",
                parent=self.root
            )
            return

        gorev = sonuc["gorev_metni"]
        zaman = sonuc["tarih_saat"]

        gecerli, mesaj = gorev_kontrol(
            gorev, zaman
        )

        if not gecerli:
            messagebox.showwarning(
                "Uyarı",
                mesaj,
                parent=self.root
            )
            return

        onay = ArayuzYoneticisi.onay_penceresi_goster(
            gorev, zaman
        )

        if not onay:
            return

        try:
            self.db.gorev_ekle(gorev, zaman)
            self.metin_alani.delete(0, tk.END)
            self.gorevleri_listele()

            messagebox.showinfo(
                "Başarılı",
                "Hatırlatıcı kaydedildi.",
                parent=self.root
            )

        except sqlite3.Error as hata:
            messagebox.showerror(
                "Kayıt Hatası",
                str(hata),
                parent=self.root
            )

    def gorev_sil(self):
        aktif_sekme = self.sekmeler.index(
            self.sekmeler.select()
        )

        tablo = (
            self.gorev_listesi
            if aktif_sekme == 0
            else self.tamamlanan_listesi
        )

        secim = tablo.selection()

        if not secim:
            messagebox.showwarning(
                "Uyarı",
                "Lütfen silinecek görevi seçiniz.",
                parent=self.root
            )
            return

        bilgiler = tablo.item(
            secim[0], "values"
        )

        gorev_id = int(bilgiler[0])
        gorev_metni = bilgiler[1]

        onay = messagebox.askyesno(
            "Silme Onayı",
            f"'{gorev_metni}' silinsin mi?",
            parent=self.root
        )

        if not onay:
            return

        try:
            silindi = self.db.gorev_sil(gorev_id)
            self.gorevleri_listele()

            if silindi:
                messagebox.showinfo(
                    "Başarılı",
                    "Görev silindi.",
                    parent=self.root
                )
            else:
                messagebox.showwarning(
                    "Uyarı",
                    "Görev bulunamadı.",
                    parent=self.root
                )

        except sqlite3.Error as hata:
            messagebox.showerror(
                "Silme Hatası",
                str(hata),
                parent=self.root
            )

    def zamanlayici_dongusu(self):
        self.zamanlayici_id = None

        if not self.calisiyor:
            return

        try:
            gorevler = (
                self.zamanlayici
                .zamani_gelen_gorevleri_getir()
            )

            for g_id, g_metin, g_zaman in gorevler:
                if not self.calisiyor:
                    break

                ArayuzYoneticisi.hatirlatma_bildirimi_goster(
                    g_metin, g_zaman
                )

                self.db.gorev_tamamla(g_id)

            if gorevler and self.calisiyor:
                self.gorevleri_listele()

        except sqlite3.Error as hata:
            if self.calisiyor:
                self.durum_metni.set(
                    f"Zamanlayıcı hatası: {hata}"
                )

        finally:
            if self.calisiyor:
                self.zamanlayici_id = self.root.after(
                    20000,
                    self.zamanlayici_dongusu
                )

    def uygulamayi_kapat(self):
        self.calisiyor = False

        if self.zamanlayici_id is not None:
            self.root.after_cancel(
                self.zamanlayici_id
            )

        self.root.destroy()

    def baslat(self):
        self.zamanlayici_id = self.root.after(
            1000,
            self.zamanlayici_dongusu
        )

        self.root.mainloop()


if __name__ == "__main__":
    uygulama = AkilliHatirlaticiUygulamasi()
    uygulama.baslat()
