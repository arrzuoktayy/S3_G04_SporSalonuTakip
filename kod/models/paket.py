from models.dogrulama import metin_dogrula, ondalik_dogrula, tam_sayi_dogrula


class UyelikPaketi:
    def __init__(self, ad, sure_ay, ucret, paket_id=None):
        self.id = paket_id
        self.ad = ad
        self.sure_ay = sure_ay
        self.ucret = ucret

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        self._ad = metin_dogrula(deger, "Paket adı", en_fazla=40)

    @property
    def sure_ay(self):
        return self._sure_ay

    @sure_ay.setter
    def sure_ay(self, deger):
        self._sure_ay = tam_sayi_dogrula(deger, "Süre (ay)", 1, 24)

    @property
    def ucret(self):
        return self._ucret

    @ucret.setter
    def ucret(self, deger):
        self._ucret = ondalik_dogrula(deger, "Ücret")

    @property
    def aylik_ucret(self):
        return round(self._ucret / self._sure_ay, 2)

    def secim_metni(self):
        return f"{self.id} - {self.ad} ({self.sure_ay} ay)"

    def veritabani_degerleri(self):
        return (self.ad, self.sure_ay, self.ucret)

    @classmethod
    def satirdan(cls, satir):
        return cls(satir["ad"], satir["sure_ay"], satir["ucret"], paket_id=satir["id"])

    def __str__(self):
        return f"{self.ad} - {self.sure_ay} ay - {self.ucret:.2f} TL"
