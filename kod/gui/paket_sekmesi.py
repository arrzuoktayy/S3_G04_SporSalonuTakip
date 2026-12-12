from gui.temel_sekme import TemelSekme


class PaketSekmesi(TemelSekme):
    BASLIK = "Paket"
    KOLONLAR = [("id", "No", 50), ("ad", "Paket adı", 160), ("sure", "Süre", 90),
                ("ucret", "Ücret", 110), ("aylik", "Aylık maliyet", 120)]

    def form_olustur(self):
        self.giris_ekle("ad", "Paket adı")
        self.giris_ekle("sure", "Süre (ay)")
        self.giris_ekle("ucret", "Ücret (TL)")

    def kayitlari_getir(self, arama):
        return self.yonetim.paketler(arama)

    def satir_degerleri(self, paket):
        return (paket.id, paket.ad, f"{paket.sure_ay} ay", f"{paket.ucret:,.2f} TL",
                f"{paket.aylik_ucret:,.2f} TL")

    def formu_doldur(self, paket):
        self.deger_yaz("ad", paket.ad)
        self.deger_yaz("sure", paket.sure_ay)
        self.deger_yaz("ucret", f"{paket.ucret:g}")

    def _form_degerleri(self):
        return (self.deger("ad"), self.deger("sure"), self.deger("ucret"))

    def ekle(self):
        self.yonetim.paket_ekle(*self._form_degerleri())

    def guncelle(self, kayit_id):
        self.yonetim.paket_guncelle(kayit_id, *self._form_degerleri())

    def sil(self, kayit_id):
        self.yonetim.paket_sil(kayit_id)

    def silme_sorusu(self, paket):
        return f"'{paket.ad}' paketi silinsin mi?"
