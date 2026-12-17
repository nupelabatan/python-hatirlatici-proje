# Akıllı Hatırlatıcı Asistanı

## Proje Hakkında

Akıllı Hatırlatıcı Asistanı, kullanıcıların doğal dilde
yazdıkları görev ve planları analiz ederek tarih ve saat
bilgilerini belirleyen, görevleri veritabanına kaydeden
ve zamanı geldiğinde bildirim gösteren Python tabanlı
bir masaüstü uygulamasıdır.

Proje, kişisel zaman yönetimini kolaylaştırmak ve günlük
görevlerin unutulmasını önlemek amacıyla geliştirilmiştir.

## Projenin Amacı

- Günlük görevlerin planlanmasını kolaylaştırmak.
- Doğal dilde yazılan zaman ifadelerini analiz etmek.
- Hatırlatıcıları kalıcı olarak saklamak.
- Zamanı gelen görevler için bildirim oluşturmak.
- Modüler ve geliştirilebilir bir yazılım ortaya koymak.

## Projenin Özellikleri

- Türkçe metin analizi
- Tarih ve saat bilgilerinin ayrıştırılması
- Görev ve zaman doğrulama
- SQLite veritabanı yönetimi
- Grafiksel kullanıcı arayüzü
- Komut satırı arayüzü (CLI)
- Hatırlatıcı oluşturma
- Bekleyen görevleri listeleme
- Tamamlanan hatırlatıcıları görüntüleme
- Görev silme
- Otomatik zaman kontrolü
- Kullanıcı onay ve bildirim pencereleri
- Otomatik test altyapısı
## Uygulama Ekran Görüntüsü

![Akıllı Hatırlatıcı Asistanı](Ekran%20görüntüsü%202026-12-17%20161132.png)

Uygulamanın ana ekranı ve bekleyen hatırlatıcıların listelenmesi.

## Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı |
|---|---|
| Python | Uygulama geliştirme |
| SQLite | Kalıcı veri saklama |
| Tkinter | Grafiksel kullanıcı arayüzü |
| Regex | Metin ve zaman analizi |
| Datetime | Tarih ve saat işlemleri |
| Pytest | Otomatik testler |
| Git | Sürüm kontrolü |
| GitHub | Kaynak kod yönetimi |

## Proje Klasör Yapısı

```text
python-hatirlatici-proje/
│
├── core/
│   ├── __init__.py
│   ├── database.py
│   ├── parser.py
│   ├── validator.py
│   └── scheduler.py
│
├── src/
│   ├── __init__.py
│   └── gui.py
│
├── docs/
│   ├── gelistirme_gunlugu.md
│   └── mimari-notlari.md
│
├── tests/
│   └── test_parser.py
│
├── main.py
├── cli.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Modül Açıklamaları

| Dosya | Açıklama |
|---|---|
| core/database.py | Veritabanı bağlantısı ve görev işlemleri |
| core/parser.py | Metin, tarih ve saat analizi |
| core/validator.py | Görev bilgilerinin doğrulanması |
| core/scheduler.py | Zamanı gelen görevlerin belirlenmesi |
| src/gui.py | Onay ve bildirim pencereleri |
| main.py | Grafiksel uygulamanın yönetimi |
| cli.py | Komut satırı üzerinden görev yönetimi |
| tests/test_parser.py | Metin analiz testleri |
| docs/ | Teknik dokümantasyon ve geliştirme günlüğü |

## Sistem Çalışma Mantığı

```mermaid
flowchart TD
    A[Kullanıcı metin girişi] --> B[Metin analizi]
    B --> C[Görev doğrulama]
    C --> D{Geçerli mi?}
    D -->|Hayır| E[Uyarı mesajı]
    D -->|Evet| F[Kullanıcı onayı]
    F -->|Onaylandı| G[SQLite veritabanı]
    F -->|Reddedildi| K[İşlemi iptal et]
    G --> H[Zamanlayıcı]
    H --> I[Hatırlatma bildirimi]
    I --> J[Görev durumunu güncelle]
```

Diyagram, grafiksel kullanıcı arayüzünün
çalışma akışını göstermektedir.

## Kurulum

Projenin çalıştırılabilmesi için Python 3 ve
Tkinter desteğinin bulunması gerekmektedir.

### 1. Projeyi indirme

```bash
git clone https://github.com/nupelabatan/python-hatirlatici-proje.git
```

### 2. Proje dizinine geçme

```bash
cd python-hatirlatici-proje
```

### 3. Test bağımlılıklarını yükleme

```bash
python -m pip install -r requirements.txt
```

## Uygulamanın Çalıştırılması

### Grafiksel kullanıcı arayüzü

```bash
python main.py
```

### Komut satırı arayüzü

```bash
python cli.py
```

Windows sistemlerde python yerine py komutu
da kullanılabilir.

## Örnek Kullanım

Uygulamanın metin giriş alanına aşağıdaki gibi
hatırlatma ifadeleri yazılabilir:

- Yarın saat 14:00 ders çalış
- Bugün saat 20:00 kitap oku
- 30 dakika sonra su iç
- 2 saat sonra toplantıya katıl
- Öbür gün saat 09:00 alışveriş yap
- 24.12.2026 saat 10:00 ödevi teslim et

Sistem, girilen metinden görev içeriğini ve
zaman bilgisini ayrıştırır.

Geçerli görevler kullanıcı onayının ardından
veritabanına kaydedilir. Hatırlatma zamanı
geldiğinde bildirim penceresi gösterilir.

## Veritabanı Yapısı

Uygulama ilk çalıştırıldığında SQLite veritabanı
otomatik olarak oluşturulur.

Veritabanı adı: hatirlatici.db

Tablo adı: gorevler

| Alan | Veri tipi | Açıklama |
|---|---|---|
| id | INTEGER | Birincil anahtar |
| gorev_metni | TEXT | Görev açıklaması |
| tarih_saat | TEXT | Hatırlatma zamanı |
| durum | TEXT | Hatırlatma durumu |
| olusturulma_zamani | TEXT | Kayıt oluşturma zamanı |

## Test Senaryoları

Proje kapsamında sekiz otomatik test senaryosu
hazırlanmıştır.

| Test | Beklenen sonuç |
|---|---|
| Yarın ifadesinin analizi | Geçerli sonuç |
| Dakika bazlı zaman analizi | Geçerli sonuç |
| Saat bazlı zaman analizi | Geçerli sonuç |
| Belirli tarih analizi | Geçerli sonuç |
| Geçersiz metin | Reddedilir |
| Boş metin | Reddedilir |
| Geçersiz tarih | Reddedilir |
| Geçersiz saat | Reddedilir |

Testleri çalıştırmak için:

```bash
python -m pytest -v
```

Klasör yapısı değiştirilmeden önce gerçekleştirilen
manuel uygulama testinde hatırlatıcı oluşturma,
veritabanına kaydetme ve bildirim gösterme
işlemleri başarıyla doğrulanmıştır.

Yeni klasör yapısı ve sekiz otomatik test senaryosu
henüz çalıştırılarak doğrulanmamıştır.

## Geliştirme Süreci

| Hafta | Çalışma |
|---|---|
| 1. Hafta | Proje planlaması ve temel altyapı |
| 2. Hafta | Veritabanı ve metin analiz modülleri |
| 3. Hafta | Zamanlayıcı ve arayüz geliştirme |
| 4. Hafta | Modüler mimari, testler ve dokümantasyon |

## Teknik Dokümantasyon

- [Geliştirme Günlüğü](docs/gelistirme_gunlugu.md)
- [Mimari Notları](docs/mimari-notlari.md)

## Sistem Sınırlamaları

- Sistem desteklenen Türkçe tarih ve zaman
  ifadelerini analiz etmektedir.
- Grafiksel uygulama açık olduğu sürece
  otomatik hatırlatma kontrolü yapılmaktadır.
- Zamanlayıcı görevleri 20 saniyelik aralıklarla
  kontrol etmektedir.
- CLI üzerinden hatırlatmalar manuel olarak
  kontrol edilmektedir.
- Sistem genel klavye girişlerini takip etmez.

## Yapay Zekâ Kullanımı

Projenin planlanması, kod geliştirme, modüler mimari
tasarımı, hata analizi, test senaryolarının hazırlanması
ve dokümantasyon süreçlerinde yapay zekâ destekli
geliştirme araçlarından yararlanılmıştır.

## Geliştirici

Nupel Abatan

Kayseri Üniversitesi

Yazılım Mühendisliği

## Proje Durumu

Kaynak kod geliştirme ve dokümantasyon
çalışmaları tamamlanmıştır.

Tamamlanma tarihi: 17.12.2026
## Uygulama Ekran Görüntüsü

![Akıllı Hatırlatıcı Asistanı](./Ekran%20g%C3%B6r%C3%BCnt%C3%BCs%C3%BC%202026-12-17%20161132.png)

