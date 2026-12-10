import tkinter as tk
from tkinter import messagebox


class ArayuzYoneticisi:

    @staticmethod
    def onay_penceresi_goster(gorev_metni, tarih_saat):
        mesaj = (
            f"Yeni bir plan tespit edildi!\n\n"
            f"Görev: {gorev_metni}\n"
            f"Tarih ve saat: {tarih_saat}\n\n"
            f"Hatırlatıcı kaydedilsin mi?"
        )

        return messagebox.askyesno(
            "Hatırlatıcı Onayı",
            mesaj,
            parent=tk._default_root
        )

    @staticmethod
    def hatirlatma_bildirimi_goster(gorev_metni, tarih_saat):
        mesaj = (
            f"Hatırlatma zamanı geldi!\n\n"
            f"Görev: {gorev_metni}\n"
            f"Tarih ve saat: {tarih_saat}"
        )

        messagebox.showinfo(
            "Akıllı Hatırlatıcı Bildirimi",
            mesaj,
            parent=tk._default_root
        )
