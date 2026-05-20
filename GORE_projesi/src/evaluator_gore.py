from lexer import Lexer
from parser_gore import Parser

class Evaluator:
    def __init__(self, ast):
        self.ast = ast
        self.bellek = {}

    def deger_hesapla(self, deger):
        if isinstance(deger, str) and deger in self.bellek:
            return self.bellek[deger]
        
        if type(deger).__name__ == 'MatematikDugumu':
            sol_sayi = int(self.deger_hesapla(deger.sol))
            sag_sayi = int(self.deger_hesapla(deger.sag))
            if deger.operator == '+': return sol_sayi + sag_sayi
            if deger.operator == '-': return sol_sayi - sag_sayi
            if deger.operator == '*': return sol_sayi * sag_sayi
            if deger.operator == '/': return sol_sayi // sag_sayi
            
        return deger

    def kosul_kontrol(self, sol, operator, sag):
        sol_deger = int(self.deger_hesapla(sol))
        sag_deger = int(self.deger_hesapla(sag))
        
        if operator == '>': return sol_deger > sag_deger
        if operator == '<': return sol_deger < sag_deger
        return False

    def blogu_calistir(self, blok):
        for dugum in blok:
            self.dugum_calistir(dugum)

    def dugum_calistir(self, dugum):
        if type(dugum).__name__ == 'AtamaDugumu':
            self.bellek[dugum.isim] = self.deger_hesapla(dugum.deger)
            
        elif type(dugum).__name__ == 'YazdirmaDugumu':
            sonuc = self.deger_hesapla(dugum.deger)
            print(str(sonuc).strip('"'))
            
        elif type(dugum).__name__ == 'KosulDugumu':
            if self.kosul_kontrol(dugum.sol, dugum.operator, dugum.sag):
                self.blogu_calistir(dugum.sa_blogu)
            else:
                if dugum.elsa_blogu:
                    self.blogu_calistir(dugum.elsa_blogu)
                    
        # YENİ EKLENEN: Döngüyü çalıştıran merkez
        elif type(dugum).__name__ == 'DonguDugumu':
            while self.kosul_kontrol(dugum.sol, dugum.operator, dugum.sag):
                self.blogu_calistir(dugum.blok)

    def calistir(self):
        self.blogu_calistir(self.ast)

# --- TEST KISMI ---
import sys
import os

# --- GORE DİLİ ÇALIŞTIRMA MERKEZİ ---
if __name__ == "__main__":
    # 1. DURUM: Eğer komutla birlikte bir dosya verildiyse dosyayı çalıştır
    if len(sys.argv) > 1:
        dosya_yolu = sys.argv[1]
        
        if not os.path.exists(dosya_yolu):
            print(f"Hata: '{dosya_yolu}' adinda bir dosya bulunamadi!")
            sys.exit(1)
            
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            gore_kodlari = dosya.read()
            
        print(f"--- {dosya_yolu} Calistiriliyor ---")
        lexer = Lexer(gore_kodlari)
        parser = Parser(lexer.analiz_et())
        evaluator = Evaluator(parser.parse())
        evaluator.calistir()
        print("-----------------------------------")
        
    # 2. DURUM: Dosya verilmediyse CANLI KODLAMA (REPL) modunu başlat
    else:
        print("--- GORE Dili Canli Kodlama Moduna Hos Geldiniz! ---")
        print("Cikmak icin 'cikis' yazip Enter'a basin.")
        
        # Belleği (değişkenleri) hafızada tutması için Evaluator'ı döngü dışında başlatıyoruz
        canli_evaluator = Evaluator([]) 
        
        while True:
            try:
                # Kullanıcıdan GORE dilinde komut iste
                komut = input("GORE > ")
                
                # Çıkış komutu
                if komut.strip().lower() == "cikis":
                    print("GORE dilinden cikiliyor. Gorusmek uzere!")
                    break
                    
                # Boş basıp geçerse hata verme, devam et
                if not komut.strip():
                    continue
                    
                # Yazılan tek satırlık kodu Lexer ve Parser'dan geçir
                lexer = Lexer(komut)
                parser = Parser(lexer.analiz_et())
                yeni_ast = parser.parse()
                
                # Ağacı Evaluator'a ver ve çalıştır (Hafızadaki eski değişkenler korunur)
                canli_evaluator.ast = yeni_ast
                canli_evaluator.calistir()
                
            except Exception as e:
                # Kurala uymayan bir şey yazılırsa program çökmesin, sadece hata versin
                print(f"Hata: {e}")