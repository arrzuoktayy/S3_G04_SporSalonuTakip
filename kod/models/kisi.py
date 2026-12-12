from abc import ABC, abstractmethod

from models.dogrulama import isim_dogrula, telefon_dogrula


class Kisi(ABC):
    def __init__(self, ad, soyad, telefon, kisi_id=None):
        self.id = kisi_id
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        self._ad = isim_dogrula(deger, "Ad")

    @property
    def soyad(self):
        return self._soyad

    @soyad.setter
    def soyad(self, deger):
        self._soyad = isim_dogrula(deger, "Soyad")

    @property
    def telefon(self):
        return self._telefon

    @telefon.setter
    def telefon(self, deger):
        self._telefon = telefon_dogrula(deger)

    @property
    def tam_ad(self):
        return f"{self._ad} {self._soyad}"

    @abstractmethod
    def rol(self):
        pass

    def secim_metni(self):
        return f"{self.id} - {self.tam_ad}"

    def __str__(self):
        return f"{self.tam_ad} ({self.rol()})"
