from datetime import date

from gui.temel_sekme import TemelSekme


class KayitSekmesi(TemelSekme):
    BASLIK = "Ders Kaydı"
    KOLONLAR = [("id", "No", 50), ("uye", "Üye", 170), ("ders", "Ders", 260),
                ("tarih", "Kayıt tarihi", 110)]

    def form_olustur(self):
        self.secim_ekle("uye", "Üye")
        self.secim_ekle("ders", "Ders")
        self.giris_ekle("tarih", "Tarih", date.today().isoformat())

    def secenekleri_yenile(self):
        self.secenek_ayarla("uye", [u.secim_metni() for u in self.yonetim.uyeler()])
        self.secenek_ayarla(
            "ders", [f"{d.secim_metni()}  {d.kayitli_sayisi}/{d.kontenjan}"
                     for d in self.yonetim.dersler()])

    def kayitlari_getir(self, arama):
        return self.yonetim.kayitlar(arama)

    def satir_degerleri(self, kayit):
        return (kayit.id, kayit.uye_adi, kayit.ders_adi, kayit.kayit_tarihi)

    def formu_doldur(self, kayit):
        self.deger_yaz("uye", self.secenegi_bul(self.alanlar["uye"]["values"], kayit.uye_id))
        self.deger_yaz("ders", self.secenegi_bul(self.alanlar["ders"]["values"], kayit.ders_id))
        self.deger_yaz("tarih", kayit.kayit_tarihi.isoformat())

    def _form_degerleri(self):
        return (self.deger("uye"), self.deger("ders"), self.deger("tarih"))

    def ekle(self):
        self.yonetim.kayit_ekle(*self._form_degerleri())

    def guncelle(self, kayit_id):
        self.yonetim.kayit_guncelle(kayit_id, *self._form_degerleri())

    def sil(self, kayit_id):
        self.yonetim.kayit_sil(kayit_id)

    def silme_sorusu(self, kayit):
        return f"{kayit.uye_adi} adlı üyenin '{kayit.ders_adi}' kaydı silinsin mi?"
