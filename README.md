# phtyon-hatirlatici-proje
# Python Akıllı Hatırlatıcı Asistanı 
"Siz sadece planınızı yazın, gerisini o düşünsün."

# Proje Hakkında
Kullanıcıların günlük metinlerinden veya notlarından tarih, saat ve görev bilgilerini regex (Düzenli İfadeler)ve Doğal Dil İşleme (NLP) yöntemleriyle otomatik olarak çıkaran akıllı bir Python asistanıdır. 
Algılanan planlar, kullanıcı onayının ardından SQLite veritabanına kaydedilir ve zamanı geldiğinde proaktif olarak bildirim (masaüstü/Telegram) aracılığıyla hatırlatılır. Geleneksel takvim uygulamalarına manuel veri girme üşengeçliğini ortadan kaldırmayı hedefler.

# Temel Özellikler
* Akıllı Metin Analizi:Yazılan cümlelerin içindeki zaman ifadelerini (Örn: "Salı 14:00'te ders çalışacağım") arka planda tarar ve yakalar.
* Etkileşimli Onay Sistemi:Bir görev tespit edildiğinde anında bir pop-up arayüzü ile kullanıcıdan veri kayıt onayı alır.
* Kalıcı Depolama: Tüm onaylı görevler, durumları ve zaman damgalarıyla birlikte yerel bir SQLite veritabanında yapılandırılmış olarak tutulur.
* Proaktif Bildirim Sistemi: Görev vakti geldiğinde doğrudan kullanıcıya hatırlatma mesajı gönderir.

# Kullanılan Teknolojiler ve Mimari
* Ana Dil: Python 
* Yazılım Mimarisi: Nesne Yönelimli Programlama 
* Veritabanı Yönetimi:SQL
* Ayrıştırma Modülü: Regex 
* Arayüz (GUI):
* Zamanlama & Bildirim: APScheduler, Telegram Bot API

```mermaid
erDiagram
    KATEGORILER ||--o{ GOREVLER : icerir
    GOREVLER ||--o{ BILDIRIM_LOGLARI : tetikler

    KATEGORILER {
        int kategori_id PK
        text kategori_adi
        text renk_kodu
    }

    GOREVLER {
        int gorev_id PK
        int kategori_id FK
        text gorev_metni
        text hedef_zaman
        text durum
        text olusturulma_zamani
    }

    BILDIRIM_LOGLARI {
        int log_id PK
        int gorev_id FK
        text gonderim_zamani
        text kanal
        int kullanici_onayi
    }
```
## 2. Hafta – Proje Geliştirmeleri (03.12.2026)

Bu hafta projenin modüler yapısının geliştirilmesine, doğal dil analizine ve hatırlatma mekanizmasına odaklanılmıştır.

### Gerçekleştirilen Çalışmalar

- **validator.py:** Görev metni, tarih ve saat bilgilerinin doğrulanması için kontrol mekanizması oluşturuldu.
- **parser.py:** Regex kullanılarak doğal dilde yazılan metinlerden görev, tarih ve saat bilgilerinin çıkarılması için analiz modülü geliştirildi.
- **scheduler.py:** Hatırlatma zamanı gelen görevlerin kontrol edilmesi ve veritabanındaki görev durumlarının güncellenmesi için zamanlayıcı oluşturuldu.
- **cli.py:** Kullanıcının terminal üzerinden hatırlatıcı oluşturabileceği, görevleri listeleyebileceği ve hatırlatmaları kontrol edebileceği bir menü hazırlandı.
- **gelistirme_gunlugu.md:** Haftalık geliştirme süreci dokümante edildi.

### Sonraki Hafta Hedefleri

- Yeni modüllerin ana programa entegre edilmesi.
- Grafiksel kullanıcı arayüzünün geliştirilmesi.
- Otomatik hatırlatma mekanizmasının oluşturulması.
- Kullanıcı onay mekanizmasının eklenmesi.
- Fonksiyonların ve modüllerin test edilmesi.

Projenin geliştirme süreci devam etmektedir.
## 3. Hafta – Proje Geliştirmeleri (10.12.2026)

Bu hafta projenin modüler yapısının güçlendirilmesine, ana program entegrasyonuna ve grafiksel kullanıcı arayüzünün geliştirilmesine odaklanılmıştır.

### Gerçekleştirilen Çalışmalar

- Ana program ile doğal dil analizi, veri doğrulama ve veritabanı modülleri entegre edildi.
- Tkinter tabanlı grafiksel kullanıcı arayüzü oluşturuldu.
- Kullanıcı onay mekanizması güncellendi.
- Zamanlayıcı modülü ana programa bağlandı.
- Uygulama açıkken 20 saniyelik aralıklarla otomatik hatırlatma kontrolü yapacak mekanizma oluşturuldu.
- Bekleyen görevlerin ana ekranda listelenmesi için gerekli kodlar eklendi.
- Kullanıcı gizliliğini korumak amacıyla uygulama içi metin girişine geçildi.
- Geliştirme günlüğü güncellendi.

### Sonraki Geliştirme Hedefleri

- Görev silme ve düzenleme özelliklerinin eklenmesi.
- Grafiksel kullanıcı arayüzünün iyileştirilmesi.
- Doğal dil analizinin geliştirilmesi.
- Birim ve entegrasyon testlerinin gerçekleştirilmesi.
- Tespit edilen hataların giderilmesi.
- Projenin teslim sürümünün hazırlanması.

Temel modüllerin entegrasyonu gerçekleştirilmiş olup çalışma testleri henüz tamamlanmamıştır.
