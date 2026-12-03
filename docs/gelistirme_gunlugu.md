# Proje Geliştirme Günlüğü

## 2. Hafta – 03.12.2026

### Adım 1 – Veri Doğrulama Modülü

`validator.py` dosyası oluşturuldu. Boş görev metinlerini, hatalı tarih formatlarını ve geçmiş tarihli hatırlatma girişlerini kontrol eden fonksiyon hazırlandı.

### Adım 2 – Doğal Dil Analizi

`parser.py` dosyası oluşturuldu. Regex kullanılarak kullanıcının yazdığı metinden görev, tarih ve saat bilgilerinin çıkarılması amaçlandı. Bugün, yarın ve öbür gün ifadeleri için tarih hesaplama işlemleri eklendi.

### Adım 3 – Hatırlatma Zamanlayıcısı

`scheduler.py` dosyası oluşturuldu. SQLite veritabanındaki bekleyen görevlerin zamanını kontrol eden ve hatırlatma zamanı gelen görevlerin durumunu güncelleyen yapı hazırlandı.

### Adım 4 – Terminal Arayüzü

`cli.py` dosyası oluşturuldu. Kullanıcının terminal üzerinden hatırlatıcı oluşturması, bekleyen görevleri listelemesi ve hatırlatmaları kontrol etmesi için bir menü hazırlandı.

### Adım 5 – Dokümantasyon

Projenin ikinci haftasında gerçekleştirilen geliştirmeler kayıt altına alındı.

## Mevcut Durum

Yeni Python modülleri oluşturularak GitHub deposuna eklendi. Modüllerin çalışma testleri, grafiksel arayüz entegrasyonu ve otomatik hatırlatma mekanizması sonraki geliştirme aşamalarında tamamlanacaktır.
