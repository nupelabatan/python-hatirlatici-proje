# Akıllı Hatırlatıcı Asistanı – Mimari Notları

## 1. Sistem Mimarisi

Proje, modüler yazılım mimarisi kullanılarak
Python programlama dili ile geliştirilmiştir.

Sistem; kullanıcı arayüzü, metin analizi,
görev doğrulama, veritabanı yönetimi ve
zamanlayıcı bileşenlerinden oluşmaktadır.

## 2. Proje Klasör Yapısı

```text
python-hatirlatici-proje/
├── core/
│   ├── __init__.py
│   ├── database.py
│   ├── parser.py
│   ├── validator.py
│   └── scheduler.py
├── src/
│   ├── __init__.py
│   └── gui.py
├── docs/
│   ├── gelistirme_gunlugu.md
│   └── mimari-notlari.md
├── tests/
│   └── test_parser.py
├── main.py
├── cli.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 3. Modüllerin Görevleri

| Modül | Görevi |
|---|---|
| database.py | SQLite veritabanı işlemleri |
| parser.py | Metinden görev ve zaman çıkarımı |
| validator.py | Görev ve tarih doğrulama |
| scheduler.py | Hatırlatma zamanlarının kontrolü |
| gui.py | Onay ve bildirim pencereleri |
| main.py | Grafiksel uygulamanın yönetimi |
| cli.py | Komut satırı arayüzü |
| test_parser.py | Metin analiz testleri |

## 4. Sistem İşleyişi

```mermaid
flowchart TD
    A[Kullanıcı girişi] --> B[Metin analizi]
    B --> C[Görev doğrulama]
    C --> D{Bilgiler geçerli mi?}
    D -->|Hayır| E[Uyarı mesajı]
    D -->|Evet| F[Grafiksel arayüzde kullanıcı onayı]
    F -->|Onaylandı| G[SQLite veritabanı]
    F -->|Reddedildi| K[İşlemi iptal et]
    G --> H[Zamanlayıcı]
    H --> I[Hatırlatma bildirimi]
    I --> J[Görev durumunun güncellenmesi]
```

Bu akış grafiksel kullanıcı arayüzünün
çalışma mantığını göstermektedir.
CLI üzerinden görevler doğrudan kaydedilebilir
ve hatırlatmalar manuel olarak kontrol edilebilir.

## 5. Veritabanı Tasarımı

Veritabanı: hatirlatici.db

Tablo: gorevler

| Alan | Veri tipi | Açıklama |
|---|---|---|
| id | INTEGER | Birincil anahtar |
| gorev_metni | TEXT | Hatırlatma içeriği |
| tarih_saat | TEXT | Hatırlatma zamanı |
| durum | TEXT | Görev durumu |
| olusturulma_zamani | TEXT | Kayıt oluşturma zamanı |

## 6. Kullanılan Teknolojiler

- Python
- SQLite
- Tkinter
- Regular Expressions (Regex)
- Datetime
- Pytest
- Git ve GitHub

## 7. Mimari Tasarımın Avantajları

- Modüler ve okunabilir kaynak kod
- Kolay bakım ve geliştirme
- Modüllerin yeniden kullanılabilmesi
- Kalıcı veri saklama
- Grafiksel ve komut satırı arayüzü
- Otomatik test altyapısı
- Sürüm kontrolü

## 8. Sistem Sınırlamaları

- Hatırlatmalar desteklenen tarih ve zaman
  ifadeleri üzerinden oluşturulmaktadır.
- Otomatik bildirimler için grafiksel
  uygulamanın açık olması gerekmektedir.
- Yeni klasör yapısı ve otomatik testler
  henüz çalıştırılarak doğrulanmamıştır.

## 9. Sonuç

Proje, görev oluşturma, zaman analizi,
veritabanı yönetimi ve hatırlatma işlemlerini
bir araya getiren modüler bir masaüstü
uygulaması olarak tasarlanmıştır.
