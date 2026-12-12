from datetime import date

from gui.temel_sekme import TemelSekme


class UyeSekmesi(TemelSekme):
    BASLIK = "Üye"
    KOLONLAR = [("id", "No", 36), ("ad", "Ad Soyad", 124), ("telefon", "Telefon", 110),
                ("paket", "Paket", 70), ("baslangic", "Başlangıç", 88),
                ("bitis", "Bitiş", 88), ("durum", "Durum", 95)]

    def form_olustur(self):
        self.giris_ekle("ad", "Ad")
        self.giris_ekle("soyad", "Soyad")
        self.giris_ekle("telefon", "Telefon")
        self.giris_ekle("eposta", "E-posta")
        self.secim_ekle("paket", "Paket")
        self.giris_ekle("baslangic", "Başlangıç", date.today().isoformat())

    def secenekleri_yenile(self):
        self.secenek_ayarla("paket", [p.secim_metni() for p in self.yonetim.paketler()])

    def kayitlari_getir(self, arama):
        return self.yonetim.uyeler(arama)

    def satir_degerleri(self, uye):
        kalan = uye.kalan_gun()
        durum = uye.durum() if kalan < 0 or kalan > 10 else f"{kalan} gün kaldı"
        return (uye.id, uye.tam_ad, uye.telefon, uye.paket_adi, uye.baslangic_tarihi,
                uye.bitis_tarihi, durum)

    def satir_etiketi(self, uye):
        if not uye.aktif_mi():
            return ("pasif",)
        return ("uyari",) if uye.kalan_gun() <= 10 else ()

    def formu_doldur(self, uye):
        self.deger_yaz("ad", uye.ad)
        self.deger_yaz("soyad", uye.soyad)
        self.deger_yaz("telefon", uye.telefon)
        self.deger_yaz("eposta", uye.eposta)
        self.deger_yaz("paket", self.secenegi_bul(self.alanlar["paket"]["values"], uye.paket_id))
        self.deger_yaz("baslangic", uye.baslangic_tarihi.isoformat())

    def _form_degerleri(self):
        return (self.deger("ad"), self.deger("soyad"), self.deger("telefon"),
                self.deger("eposta"), self.deger("paket"), self.deger("baslangic"))

    def ekle(self):
        self.yonetim.uye_ekle(*self._form_degerleri())

    def guncelle(self, kayit_id):
        self.yonetim.uye_guncelle(kayit_id, *self._form_degerleri())

    def sil(self, kayit_id):
        self.yonetim.uye_sil(kayit_id)

    def silme_sorusu(self, uye):
        return f"{uye.tam_ad} silinsin mi?\nÜyenin tüm ders kayıtları da silinecek."
