from gui.temel_sekme import TemelSekme


class AntrenorSekmesi(TemelSekme):
    BASLIK = "Antrenör"
    KOLONLAR = [("id", "No", 50), ("ad", "Ad Soyad", 180), ("telefon", "Telefon", 130),
                ("uzmanlik", "Uzmanlık", 200)]

    def form_olustur(self):
        self.giris_ekle("ad", "Ad")
        self.giris_ekle("soyad", "Soyad")
        self.giris_ekle("telefon", "Telefon")
        self.giris_ekle("uzmanlik", "Uzmanlık")

    def kayitlari_getir(self, arama):
        return self.yonetim.antrenorler(arama)

    def satir_degerleri(self, antrenor):
        return (antrenor.id, antrenor.tam_ad, antrenor.telefon, antrenor.uzmanlik)

    def formu_doldur(self, antrenor):
        self.deger_yaz("ad", antrenor.ad)
        self.deger_yaz("soyad", antrenor.soyad)
        self.deger_yaz("telefon", antrenor.telefon)
        self.deger_yaz("uzmanlik", antrenor.uzmanlik)

    def _form_degerleri(self):
        return (self.deger("ad"), self.deger("soyad"), self.deger("telefon"),
                self.deger("uzmanlik"))

    def ekle(self):
        self.yonetim.antrenor_ekle(*self._form_degerleri())

    def guncelle(self, kayit_id):
        self.yonetim.antrenor_guncelle(kayit_id, *self._form_degerleri())

    def sil(self, kayit_id):
        self.yonetim.antrenor_sil(kayit_id)

    def silme_sorusu(self, antrenor):
        return f"{antrenor.tam_ad} silinsin mi?"
