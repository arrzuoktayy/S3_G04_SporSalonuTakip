from gui.temel_sekme import TemelSekme
from models.dogrulama import GUNLER


class DersSekmesi(TemelSekme):
    BASLIK = "Ders"
    KOLONLAR = [("id", "No", 50), ("ad", "Ders", 170), ("antrenor", "Antrenör", 130),
                ("gun", "Gün", 90), ("saat", "Saat", 60), ("doluluk", "Doluluk", 80),
                ("bos", "Boş yer", 70)]

    def form_olustur(self):
        self.giris_ekle("ad", "Ders adı")
        self.secim_ekle("antrenor", "Antrenör")
        self.secim_ekle("gun", "Gün", GUNLER)
        self.giris_ekle("saat", "Saat", "18:00")
        self.giris_ekle("kontenjan", "Kontenjan", "10")

    def secenekleri_yenile(self):
        self.secenek_ayarla("antrenor",
                            [a.secim_metni() for a in self.yonetim.antrenorler()])

    def kayitlari_getir(self, arama):
        return self.yonetim.dersler(arama)

    def satir_degerleri(self, ders):
        return (ders.id, ders.ad, ders.antrenor_adi, ders.gun, ders.saat,
                f"{ders.kayitli_sayisi}/{ders.kontenjan}", ders.bos_yer)

    def satir_etiketi(self, ders):
        return ("uyari",) if ders.dolu_mu() else ()

    def formu_doldur(self, ders):
        self.deger_yaz("ad", ders.ad)
        self.deger_yaz("antrenor",
                       self.secenegi_bul(self.alanlar["antrenor"]["values"], ders.antrenor_id))
        self.deger_yaz("gun", ders.gun)
        self.deger_yaz("saat", ders.saat)
        self.deger_yaz("kontenjan", ders.kontenjan)

    def _form_degerleri(self):
        return (self.deger("ad"), self.deger("antrenor"), self.deger("gun"),
                self.deger("saat"), self.deger("kontenjan"))

    def ekle(self):
        self.yonetim.ders_ekle(*self._form_degerleri())

    def guncelle(self, kayit_id):
        self.yonetim.ders_guncelle(kayit_id, *self._form_degerleri())

    def sil(self, kayit_id):
        self.yonetim.ders_sil(kayit_id)

    def silme_sorusu(self, ders):
        return (f"'{ders.ad}' dersi silinsin mi?\n"
                f"Bu derse kayıtlı {ders.kayitli_sayisi} üyenin kaydı da silinecek.")
