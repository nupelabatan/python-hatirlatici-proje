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
## 3. Hafta – 10.12.2026

### Adım 1 – Mevcut Kodların İncelenmesi

Ana program ve grafiksel arayüz dosyaları incelendi. Önceki hafta oluşturulan modüllerle mevcut kodlar arasındaki uyumsuzluklar belirlendi.

### Adım 2 – Ana Program Entegrasyonu

`main.py` dosyası yeniden düzenlendi. Doğal dil analizi, veri doğrulama ve veritabanı modülleri ana programa bağlandı. Gizlilik açısından genel klavye dinleme yerine uygulama içerisinden metin girişi tercih edildi.

### Adım 3 – Grafiksel Arayüzün Güncellenmesi

`gui.py` dosyası güncellendi. Kullanıcı onay pencereleri ve hatırlatma bildirimleri ana uygulamayla uyumlu hale getirildi.

### Adım 4 – Zamanlayıcı Modülünün Geliştirilmesi

`scheduler.py` dosyası yeniden düzenlendi. Tarih formatı kontrolü ve ortak veritabanı kullanımı eklendi.

### Adım 5 – Otomatik Hatırlatma Entegrasyonu

Zamanlayıcı modülü ana programa bağlandı. Uygulama açıkken bekleyen görevlerin 20 saniyelik aralıklarla kontrol edilmesine yönelik mekanizma oluşturuldu.

### Adım 6 – Görev Listeleme

Tkinter Treeview bileşeni kullanılarak bekleyen hatırlatıcıların ana ekranda gösterilmesi ve görev listesinin dinamik olarak güncellenmesi için gerekli kodlar eklendi.

### Mevcut Durum

Temel modüllerin entegrasyonu gerçekleştirildi. Uygulamanın çalışma testleri, görev silme işlemleri, arayüz iyileştirmeleri ve doğal dil analizi geliştirmeleri sonraki çalışma aşamalarında tamamlanacaktır.
## 4. Hafta – Projenin Tamamlanması

Tarih: 17.12.2026

### Yapılan Çalışmalar

- SQLite veritabanı modülü geliştirildi.
- Metin analiz algoritması iyileştirildi.
- Grafiksel kullanıcı arayüzü güncellendi.
- Bekleyen ve tamamlanan görevler için sekmeler oluşturuldu.
- Görev silme ve liste yenileme özellikleri eklendi.
- Proje modüler klasör yapısına dönüştürüldü.
- Core ve src paketleri düzenlendi.
- Main ve CLI dosyaları ana dizine taşındı.
- Modüller arasındaki import bağlantıları güncellendi.
- Sekiz otomatik test senaryosu hazırlandı.
- Kullanılmayan kütüphaneler kaldırıldı.

### Test ve Değerlendirme

Klasör yapısı değiştirilmeden önce uygulama
çalıştırılarak hatırlatıcı oluşturma, veritabanına
kaydetme ve zamanı geldiğinde bildirim gösterme
işlemleri başarıyla doğrulandı.

Yeni klasör yapısı ve otomatik test senaryoları
henüz çalıştırılarak doğrulanmadı.

### Sonuç

Akıllı Hatırlatıcı Asistanı projesinin geliştirme
ve kaynak kod düzenleme çalışmaları tamamlandı.
Proje modüler ve geliştirilebilir bir yapıya
kavuşturuldu.
