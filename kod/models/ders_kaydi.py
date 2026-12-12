from datetime import date

from models.dogrulama import tarih_coz, TARIH_BICIMI


class DersKaydi:
    def __init__(self, uye_id, ders_id, kayit_tarihi=None, kayit_id=None,
                 uye_adi="", ders_adi=""):
        self.id = kayit_id
        self.uye_id = uye_id
        self.ders_id = ders_id
        self.kayit_tarihi = kayit_tarihi or date.today()
        self.uye_adi = uye_adi
        self.ders_adi = ders_adi

    @property
    def kayit_tarihi(self):
        return self._kayit_tarihi

    @kayit_tarihi.setter
    def kayit_tarihi(self, deger):
        self._kayit_tarihi = tarih_coz(deger, "Kayıt tarihi")

    def veritabani_degerleri(self):
        return (self.uye_id, self.ders_id, self._kayit_tarihi.strftime(TARIH_BICIMI))

    @classmethod
    def satirdan(cls, satir):
        return cls(satir["uye_id"], satir["ders_id"], satir["kayit_tarihi"],
                   kayit_id=satir["id"], uye_adi=satir["uye_adi"],
                   ders_adi=satir["ders_adi"])
