from datetime import date

from models.dogrulama import ay_ekle, eposta_dogrula, tarih_coz, TARIH_BICIMI
from models.kisi import Kisi


class Uye(Kisi):
    def __init__(self, ad, soyad, telefon, eposta, paket_id, baslangic_tarihi,
                 bitis_tarihi=None, uye_id=None, paket_adi=""):
        super().__init__(ad, soyad, telefon, uye_id)
        self.eposta = eposta
        self.paket_id = paket_id
        self.baslangic_tarihi = baslangic_tarihi
        self._bitis_tarihi = tarih_coz(bitis_tarihi) if bitis_tarihi else None
        self.paket_adi = paket_adi

    @property
    def eposta(self):
        return self._eposta

    @eposta.setter
    def eposta(self, deger):
        self._eposta = eposta_dogrula(deger)

    @property
    def baslangic_tarihi(self):
        return self._baslangic_tarihi

    @baslangic_tarihi.setter
    def baslangic_tarihi(self, deger):
        self._baslangic_tarihi = tarih_coz(deger, "Başlangıç tarihi")

    @property
    def bitis_tarihi(self):
        return self._bitis_tarihi

    def uyelik_baslat(self, paket):
        self.paket_id = paket.id
        self.paket_adi = paket.ad
        self._bitis_tarihi = ay_ekle(self._baslangic_tarihi, paket.sure_ay)

    def aktif_mi(self, bugun=None):
        bugun = bugun or date.today()
        return (
            self._bitis_tarihi is not None
            and self._baslangic_tarihi <= bugun <= self._bitis_tarihi
        )

    def kalan_gun(self, bugun=None):
        bugun = bugun or date.today()
        return (self._bitis_tarihi - bugun).days if self._bitis_tarihi else 0

    def durum(self):
        return "Aktif" if self.aktif_mi() else "Süresi doldu"

    def rol(self):
        return "Üye"

    def veritabani_degerleri(self):
        return (self.ad, self.soyad, self.telefon, self.eposta, self.paket_id,
                self._baslangic_tarihi.strftime(TARIH_BICIMI),
                self._bitis_tarihi.strftime(TARIH_BICIMI))

    @classmethod
    def satirdan(cls, satir):
        return cls(satir["ad"], satir["soyad"], satir["telefon"], satir["eposta"],
                   satir["paket_id"], satir["baslangic_tarihi"], satir["bitis_tarihi"],
                   uye_id=satir["id"], paket_adi=satir["paket_adi"])
