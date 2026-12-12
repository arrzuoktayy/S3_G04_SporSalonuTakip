from models.dogrulama import metin_dogrula
from models.kisi import Kisi


class Antrenor(Kisi):
    def __init__(self, ad, soyad, telefon, uzmanlik, antrenor_id=None):
        super().__init__(ad, soyad, telefon, antrenor_id)
        self.uzmanlik = uzmanlik

    @property
    def uzmanlik(self):
        return self._uzmanlik

    @uzmanlik.setter
    def uzmanlik(self, deger):
        self._uzmanlik = metin_dogrula(deger, "Uzmanlık alanı", en_fazla=40)

    def rol(self):
        return "Antrenör"

    def veritabani_degerleri(self):
        return (self.ad, self.soyad, self.telefon, self.uzmanlik)

    @classmethod
    def satirdan(cls, satir):
        return cls(satir["ad"], satir["soyad"], satir["telefon"], satir["uzmanlik"],
                   antrenor_id=satir["id"])
