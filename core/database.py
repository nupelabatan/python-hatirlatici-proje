import sqlite3
from datetime import datetime
from contextlib import closing


class VeritabaniYoneticisi:

    def __init__(self, db_adi="hatirlatici.db"):
        self.db_adi = db_adi
        self.tablo_olustur()

    def baglan(self):
        return sqlite3.connect(self.db_adi)

    def tablo_olustur(self):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS gorevler (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    gorev_metni TEXT NOT NULL,
                    tarih_saat TEXT NOT NULL,
                    durum TEXT DEFAULT 'Bekliyor',
                    olusturulma_zamani TEXT
                )
            """)
            conn.commit()

    def gorev_ekle(self, gorev_metni, tarih_saat):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            simdi = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            cursor.execute("""
                INSERT INTO gorevler (
                    gorev_metni,
                    tarih_saat,
                    olusturulma_zamani
                )
                VALUES (?, ?, ?)
            """, (gorev_metni, tarih_saat, simdi))

            conn.commit()
            return cursor.lastrowid

    def bekleyen_gorevleri_getir(self):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, gorev_metni, tarih_saat
                FROM gorevler
                WHERE durum = 'Bekliyor'
                ORDER BY tarih_saat ASC
            """)

            return cursor.fetchall()

    def tamamlanan_gorevleri_getir(self):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, gorev_metni, tarih_saat
                FROM gorevler
                WHERE durum = 'Hatirlatildi'
                ORDER BY tarih_saat DESC
            """)

            return cursor.fetchall()

    def tum_gorevleri_getir(self):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, gorev_metni, tarih_saat, durum
                FROM gorevler
                ORDER BY tarih_saat ASC
            """)

            return cursor.fetchall()

    def gorev_tamamla(self, gorev_id):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE gorevler
                SET durum = 'Hatirlatildi'
                WHERE id = ?
            """, (gorev_id,))

            conn.commit()
            return cursor.rowcount > 0

    def gorev_sil(self, gorev_id):
        with closing(self.baglan()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM gorevler
                WHERE id = ?
            """, (gorev_id,))

            conn.commit()
            return cursor.rowcount > 0
