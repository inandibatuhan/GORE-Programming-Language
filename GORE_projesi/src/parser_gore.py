from lexer import Lexer

class AtamaDugumu:
    def __init__(self, tip, isim, deger):
        self.tip = tip
        self.isim = isim
        self.deger = deger

class YazdirmaDugumu:
    def __init__(self, deger):
        self.deger = deger

class MatematikDugumu:
    def __init__(self, sol, operator, sag):
        self.sol = sol
        self.operator = operator
        self.sag = sag

class KosulDugumu:
    def __init__(self, sol, operator, sag, sa_blogu, elsa_blogu):
        self.sol = sol
        self.operator = operator
        self.sag = sag
        self.sa_blogu = sa_blogu
        self.elsa_blogu = elsa_blogu

# YENİ EKLENEN: while (dönme) döngüsünü tutacak yapı
class DonguDugumu:
    def __init__(self, sol, operator, sag, blok):
        self.sol = sol
        self.operator = operator
        self.sag = sag
        self.blok = blok

class Parser:
    def __init__(self, tokenler):
        self.tokenler = tokenler
        self.pozisyon = 0

    def mevcut_token(self):
        if self.pozisyon < len(self.tokenler):
            return self.tokenler[self.pozisyon]
        return None

    def tuket(self, beklenen_tip):
        mevcut = self.mevcut_token()
        if mevcut and mevcut.tip == beklenen_tip:
            self.pozisyon += 1
            return mevcut
        else:
            bulunan = mevcut.tip if mevcut else "Dosya Sonu"
            raise SyntaxError(f"Syntax Error: '{beklenen_tip}' bekleniyordu, ancak '{bulunan}' bulundu.")

    def parse(self):
        ast = []
        while self.mevcut_token() is not None:
            dugum = self.parse_ifade()
            if dugum: ast.append(dugum)
            else: self.pozisyon += 1
        return ast

    def parse_ifade(self):
        token = self.mevcut_token()
        if not token: return None

        if token.tip in ['TIP_NET', 'TIP_ELYAZ', 'TIP_ZEKA']:
            tip_token = self.tuket(token.tip)
            isim_token = self.tuket('KELIME')
            self.tuket('ESITTIR')
            
            sol_token = self.mevcut_token()
            self.tuket(sol_token.tip)
            
            sonraki = self.mevcut_token()
            if sonraki and sonraki.tip in ['ARTI', 'EKSI', 'CARPI', 'BOLU']:
                op_token = self.tuket(sonraki.tip)
                sag_token = self.mevcut_token()
                self.tuket(sag_token.tip)
                deger_ast = MatematikDugumu(sol_token.deger, op_token.deger, sag_token.deger)
            else:
                deger_ast = sol_token.deger
                
            self.tuket('NOKTALI_VIRGUL')
            return AtamaDugumu(tip_token.deger, isim_token.deger, deger_ast)
            
        elif token.tip == 'KOMUT_YAZLA':
            self.tuket('KOMUT_YAZLA')
            self.tuket('SOL_PARANTEZ')
            yazdirilacak = self.mevcut_token()
            self.tuket(yazdirilacak.tip)
            self.tuket('SAG_PARANTEZ')
            self.tuket('NOKTALI_VIRGUL')
            return YazdirmaDugumu(yazdirilacak.deger)
            
        elif token.tip == 'KOSUL_SA':
            self.tuket('KOSUL_SA')
            self.tuket('SOL_PARANTEZ')
            sol = self.mevcut_token()
            self.tuket(sol.tip)
            operator_token = self.mevcut_token()
            self.tuket(operator_token.tip)
            sag = self.mevcut_token()
            self.tuket(sag.tip)
            self.tuket('SAG_PARANTEZ')
            
            sa_blogu = self.parse_blok()
            elsa_blogu = []
            
            mevcut = self.mevcut_token()
            if mevcut and mevcut.tip == 'KOSUL_ELSA':
                self.tuket('KOSUL_ELSA')
                elsa_blogu = self.parse_blok()
                
            return KosulDugumu(sol.deger, operator_token.deger, sag.deger, sa_blogu, elsa_blogu)
            
        # YENİ EKLENEN: dönme (while) döngüsü kontrolü
        elif token.tip == 'DONGU_DONME':
            self.tuket('DONGU_DONME')
            self.tuket('SOL_PARANTEZ')
            sol = self.mevcut_token()
            self.tuket(sol.tip)
            operator_token = self.mevcut_token()
            self.tuket(operator_token.tip)
            sag = self.mevcut_token()
            self.tuket(sag.tip)
            self.tuket('SAG_PARANTEZ')
            
            blok = self.parse_blok()
            return DonguDugumu(sol.deger, operator_token.deger, sag.deger, blok)
            
        # Eğer değişken değerini güncelliyorsak (sayac = sayac + 1;)
        elif token.tip == 'KELIME':
            isim_token = self.tuket('KELIME')
            self.tuket('ESITTIR')
            sol_token = self.mevcut_token()
            self.tuket(sol_token.tip)
            
            sonraki = self.mevcut_token()
            if sonraki and sonraki.tip in ['ARTI', 'EKSI', 'CARPI', 'BOLU']:
                op_token = self.tuket(sonraki.tip)
                sag_token = self.mevcut_token()
                self.tuket(sag_token.tip)
                deger_ast = MatematikDugumu(sol_token.deger, op_token.deger, sag_token.deger)
            else:
                deger_ast = sol_token.deger
                
            self.tuket('NOKTALI_VIRGUL')
            # AtamaDugumu'nu tip belirtmeden ('guncelleme') kullanıyoruz
            return AtamaDugumu('guncelleme', isim_token.deger, deger_ast)

        return None

    def parse_blok(self):
        blok_ast = []
        self.tuket('SOL_SUSLU')
        while self.mevcut_token() and self.mevcut_token().tip != 'SAG_SUSLU':
            dugum = self.parse_ifade()
            if dugum: blok_ast.append(dugum)
        self.tuket('SAG_SUSLU')
        return blok_ast