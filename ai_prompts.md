# Yapay Zeka (AI) Kullanım Raporu ve Geliştirme Günlüğü

Bu projede kodlama, hata ayıklama ve mimari tasarım süreçlerinde yapay zeka (Gemini) desteği alınmıştır. Ödev yönergesine uygun olarak, sorulan promptlar, alınan destekler ve projeye entegrasyon süreçleri tarihleriyle birlikte aşağıda raporlanmıştır.

### Geliştirme Logları

**Tarih:** 20 Mayıs 2026
* **Prompt 1 (Hata Ayıklama):** "[Terminal Hata Görseli - NameError: name 'Lexer' is not defined] bunu verdi"
    * **Alınan Destek:** Hataya sebep olan modül bağlantısı eksikliği açıklandı. `parser_gore.py` dosyasının Lexer'ı tanıyabilmesi için gerekli olan import kodu sağlandı.
    * **Entegrasyon:** `from lexer import Lexer` komutu `parser_gore.py` dosyasının 1. satırına eklenerek modüller arası bağlantı sorunu çözüldü ve Soyut Sözdizim Ağacı (AST) başarılı bir şekilde oluşturuldu.

**Tarih:** 20 Mayıs 2026
* **Prompt 2 (Anlamsal Analiz ve Evaluator):** "[Terminal Çıktı Görseli] olduysa devam edelim"
    * **Alınan Destek:** Projenin son aşaması olan Anlamsal Analiz (Semantic Analysis) ve bellekte değişken tutma mantığı açıklandı. AST düğümlerini gezerek değişkenleri hafızaya alan temel `evaluator_gore.py` kodu üretildi.
    * **Entegrasyon:** `evaluator_gore.py` dosyası oluşturuldu ve içine bellek (Symbol Table) yapısını kuran sınıf eklenerek test edildi.

**Tarih:** 20 Mayıs 2026
* **Prompt 3 (Yazdırma Komutu Ekleme):** "[Terminal Çıktı Görseli] yaptım cıktı verdi doğruysa devam edelim"
    * **Alınan Destek:** GORE dilinin ekrana veri yazdırması için gereken `yazla` komutunun altyapısı sağlandı.
    * **Entegrasyon:** Hem `parser_gore.py` dosyasına `YazdirmaDugumu` sınıfı eklendi hem de Evaluator dosyası bu düğümü okuyup Python'ın `print` fonksiyonunu tetikleyecek şekilde güncellendi.

**Tarih:** 20 Mayıs 2026
* **Prompt 4 (Matematiksel İşlemler):** "evet devam edelim ödevimden dışarı cıkmamaya da özen gösterelim"
    * **Alınan Destek:** Toplama, çıkarma, çarpma ve bölme işlemleri için gereken Lexer, Parser ve Evaluator güncellemeleri sağlandı.
    * **Entegrasyon:** Tüm dosyalar eşzamanlı olarak güncellendi. `MatematikDugumu` sisteme dahil edilerek değişkenlerin ve sayıların birbiriyle işleme girmesi sağlandı.

**Tarih:** 20 Mayıs 2026
* **Prompt 5 (Koşul ve Döngülerin Eklenmesi):** "tmdır devam edelim" ve sonrasında "bunuda yaptım sıra da ne var"
    * **Alınan Destek:** `sa` (if), `elsa` (else) ve `dönme` (while) blokları için gereken mantıksal kontroller (<, >) ve blok okuma (süslü parantez ayrıştırma) fonksiyonları sağlandı.
    * **Entegrasyon:** Parser'a `KosulDugumu` ve `DonguDugumu` eklendi. Evaluator, blokların içindeki kodları Python'ın kendi if/while algoritmalarını kullanarak çalıştıracak şekilde revize edildi.

**Tarih:** 20 Mayıs 2026
* **Prompt 6 (REPL - Canlı Kodlama Altyapısı):** "hayır ben kendi elimle yazmak istiyorum bunu nasıl yapıcam"
    * **Alınan Destek:** Dilin standart bir dosya okuyucu olmaktan çıkıp, anlık terminal komutlarıyla çalışabilmesi (REPL - Read-Eval-Print Loop) için gereken terminal döngüsü kodu yazıldı.
    * **Entegrasyon:** `evaluator_gore.py` dosyasının giriş (`__main__`) kısmı tamamen değiştirildi. `sys.argv` kullanılarak hem `.gore` uzantılı dosyaları okuma yeteneği hem de terminalde `GORE >` istemcisiyle canlı kod çalıştırma yeteneği eklendi.

**Tarih:** 20 Mayıs 2026
* **Prompt 7 (Hata Ayıklama - Dosya Okuma):** "[Terminal Hata Görseli - SyntaxError: 'ESITTIR' bekleniyordu, ancak 'KELIME' bulundu.] böyle dedi"
    * **Alınan Destek:** Örnek `.gore` dosyası terminalden çalıştırılırken ortaya çıkan syntax hatasının sebebi incelendi. Sistemin henüz yorum satırlarını (`//`) tanımadığı tespit edildi.
    * **Entegrasyon:** Örnek kod dosyasının başındaki yorum satırları silinerek kod temizlendi ve yorumlayıcının dosyayı başarıyla okuyup işlemesi sağlandı.