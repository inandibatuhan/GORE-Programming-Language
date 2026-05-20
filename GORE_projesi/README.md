# GORE Programlama Dili ve Yorumlayıcısı

**Geliştirici:** Ebrar Batuhan İnandı  
**Ders:** BIL206 - Programlama Dillerinin Prensipleri Dönem Ödevi  

## 1. Projenin Amacı
Bu proje, kendi tasarladığım "GORE" adlı programlama dilinin sözcüksel analiz (lexical analysis), sözdizimsel analiz (syntax analysis) ve anlamsal analiz (semantic analysis) süreçlerini barındıran sıfırdan yazılmış bir yorumlayıcıyı (interpreter) içermektedir. Yorumlayıcı Python dili kullanılarak geliştirilmiştir.

## 2. GORE Dili Özellikleri
GORE dili, sadeliği ve Türkçe anahtar kelimeleriyle öne çıkan, öğrenmesi kolay bir dildir.

* **Değişken Tipleri:**
    * `net` : Tamsayılar (int)
    * `elyaz` : Metinler (string)
    * `zeka` : Mantıksal değerler (boolean - `ol` / `nol`)
* **Temel Komutlar:**
    * `yazla()` : Ekrana yazdırma (print)
* **Kontrol Blokları:**
    * `sa` ve `elsa` : Koşullu ifadeler (if-else)
    * `dönme` : Döngü yapısı (while)

## 3. Gramer Yapısı (EBNF / CFG)
GORE dilinin çalışma kurallarını belirleyen Context-Free Grammar (CFG) tablosu:

<program>      ::= <ifade>*
<ifade>        ::= <tanimlama> | <atama> | <sa_blogu> | <dönme_blogu> | <yazla_komutu>
<tanimlama>    ::= ("net" | "elyaz" | "zeka") <degisken_adi> "=" <deger> ";"
<atama>        ::= <degisken_adi> "=" <deger> ";"
<sa_blogu>     ::= "sa" "(" <kosul> ")" "{" <ifade>* "}" [ "elsa" "{" <ifade>* "}" ]
<dönme_blogu>  ::= "dönme" "(" <kosul> ")" "{" <ifade>* "}"
<yazla_komutu> ::= "yazla" "(" <deger> ")" ";"


## 4. Kurulum ve Çalıştırma
Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz:

1. Repoyu bilgisayarınıza indirin.
2. Terminali açın ve projenin ana dizinine gidin.
3. `/examples` klasöründeki örnek dosyaları çalıştırmak için şu komutları kullanın:
   - `python src/evaluator_gore.py examples/ornek1_matematik.gore`
   - `python src/evaluator_gore.py examples/ornek2_kosul.gore`
   - `python src/evaluator_gore.py examples/ornek3_dongu.gore`
4. **Canlı Kodlama (REPL) Modu:** Hiçbir dosya belirtmeden sadece `python src/evaluator_gore.py` yazarak GORE dilinde anlık kod yazmaya başlayabilirsiniz.