import re

class Token:
    def __init__(self, tip, deger):
        self.tip = tip
        self.deger = deger

    def __repr__(self):
        return f"Token({self.tip}, '{self.deger}')"

class Lexer:
    def __init__(self, kod):
        self.kod = kod
        self.tokenler = []
        self.kurallar = [
            ('SAYI', r'\d+'),
            ('METIN', r'".*?"'),
            ('KELIME', r'[a-zA-Z_]\w*'),
            ('ESITTIR', r'='),
            ('ARTI', r'\+'),
            ('EKSI', r'-'),       # YENİ
            ('CARPI', r'\*'),     # YENİ
            ('BOLU', r'/'),       # YENİ
            ('KUCUKTUR', r'<'),
            ('BUYUKTUR', r'>'),
            ('NOKTALI_VIRGUL', r';'),
            ('SOL_PARANTEZ', r'\('),
            ('SAG_PARANTEZ', r'\)'),
            ('SOL_SUSLU', r'\{'),
            ('SAG_SUSLU', r'\}'),
            ('BOSLUK', r'[ \t\n]+'),
        ]
        self.anahtar_kelimeler = {
            'net': 'TIP_NET', 'elyaz': 'TIP_ELYAZ', 'zeka': 'TIP_ZEKA',
            'ol': 'DEGER_OL', 'nol': 'DEGER_NOL', 'sa': 'KOSUL_SA',
            'elsa': 'KOSUL_ELSA', 'dönme': 'DONGU_DONME', 'yazla': 'KOMUT_YAZLA'
        }

    def analiz_et(self):
        pozisyon = 0
        while pozisyon < len(self.kod):
            eslesme_bulundu = False
            for tip, regex in self.kurallar:
                desen = re.compile(regex)
                eslesme = desen.match(self.kod, pozisyon)
                if eslesme:
                    deger = eslesme.group(0)
                    if tip != 'BOSLUK': 
                        if tip == 'KELIME' and deger in self.anahtar_kelimeler:
                            tip = self.anahtar_kelimeler[deger]
                        self.tokenler.append(Token(tip, deger))
                    pozisyon = eslesme.end()
                    eslesme_bulundu = True
                    break
            if not eslesme_bulundu:
                raise RuntimeError(f"Gecersiz karakter tespit edildi: {self.kod[pozisyon]}")
        return self.tokenler