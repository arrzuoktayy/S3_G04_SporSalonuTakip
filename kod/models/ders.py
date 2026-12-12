from models.dogrulama import gun_dogrula, metin_dogrula, saat_dogrula, tam_sayi_dogrula


class Ders:
    def __init__(self, ad, antrenor_id, gun, saat, kontenjan, ders_id=None,
                 antrenor_adi="", kayitli_sayisi=0):
        self.id = ders_id
        self.ad = ad
        self.antrenor_id = antrenor_id
        self.gun = gun
        self.saat = saat
        self.kontenjan = kontenjan
        self.antrenor_adi = antrenor_adi
        self.kayitli_sayisi = kayitli_sayisi

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        self._ad = metin_dogrula(deger, "Ders adı", en_fazla=40)

    @property
    def gun(self):
        return self._gun

    @gun.setter
    def gun(self, deger):
        self._gun = gun_dogrula(deger)

    @property
    def saat(self):
        return self._saat

    @saat.setter
    def saat(self, deger):
        self._saat = saat_dogrula(deger)

    @property
    def kontenjan(self):
        return self._kontenjan

    @kontenjan.setter
    def kontenjan(self, deger):
        self._kontenjan = tam_sayi_dogrula(deger, "Kontenjan", 1, 100)

    @property
    def bos_yer(self):
        return max(self._kontenjan - self.kayitli_sayisi, 0)

    def dolu_mu(self):
        return self.kayitli_sayisi >= self._kontenjan

    def secim_metni(self):
        return f"{self.id} - {self.ad} ({self.gun} {self.saat})"

    def veritabani_degerleri(self):
        return (self.ad, self.antrenor_id, self.gun, self.saat, self.kontenjan)

    @classmethod
    def satirdan(cls, satir):
        return cls(satir["ad"], satir["antrenor_id"], satir["gun"], satir["saat"],
                   satir["kontenjan"], ders_id=satir["id"],
                   antrenor_adi=satir["antrenor_adi"],
                   kayitli_sayisi=satir["kayitli_sayisi"])
