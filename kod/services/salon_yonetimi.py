from models.antrenor import Antrenor
from models.ders import Ders
from models.ders_kaydi import DersKaydi
from models.dogrulama import secimden_id
from models.hatalar import IsKuraliHatasi
from models.paket import UyelikPaketi
from models.uye import Uye


class SalonYonetimi:
    def __init__(self, veritabani):
        self._db = veritabani

    def paketler(self, arama=""):
        return self._db.paketleri_listele(arama)

    def paket_ekle(self, ad, sure_ay, ucret):
        paket = UyelikPaketi(ad, sure_ay, ucret)
        self._paket_adi_benzersiz_mi(paket.ad)
        return self._db.paket_ekle(paket)

    def paket_guncelle(self, paket_id, ad, sure_ay, ucret):
        paket = UyelikPaketi(ad, sure_ay, ucret, paket_id=paket_id)
        self._paket_adi_benzersiz_mi(paket.ad, haric_id=paket_id)
        self._db.paket_guncelle(paket)

    def paket_sil(self, paket_id):
        kullanan = self._db.paketi_kullanan_uye_sayisi(paket_id)
        if kullanan:
            raise IsKuraliHatasi(
                f"Bu paketi kullanan {kullanan} üye var. Önce üyelerin paketini değiştirin.")
        self._db.paket_sil(paket_id)

    def _paket_adi_benzersiz_mi(self, ad, haric_id=None):
        for p in self._db.paketleri_listele():
            if p.ad.lower() == ad.lower() and p.id != haric_id:
                raise IsKuraliHatasi(f"'{ad}' adında bir paket zaten var.")

    def _paketi_bul(self, secim):
        paket = self._db.paket_getir(secimden_id(secim, "paket"))
        if paket is None:
            raise IsKuraliHatasi("Seçilen paket bulunamadı. Listeyi yenileyin.")
        return paket

    def uyeler(self, arama=""):
        return self._db.uyeleri_listele(arama)

    def uye_ekle(self, ad, soyad, telefon, eposta, paket_secimi, baslangic):
        uye = Uye(ad, soyad, telefon, eposta, None, baslangic)
        uye.uyelik_baslat(self._paketi_bul(paket_secimi))
        self._telefon_kontrol("uyeler", uye.telefon)
        return self._db.uye_ekle(uye)

    def uye_guncelle(self, uye_id, ad, soyad, telefon, eposta, paket_secimi, baslangic):
        uye = Uye(ad, soyad, telefon, eposta, None, baslangic, uye_id=uye_id)
        uye.uyelik_baslat(self._paketi_bul(paket_secimi))
        self._telefon_kontrol("uyeler", uye.telefon, haric_id=uye_id)
        self._db.uye_guncelle(uye)

    def uye_sil(self, uye_id):
        self._db.uye_sil(uye_id)

    def _telefon_kontrol(self, tablo, telefon, haric_id=None):
        if self._db.telefon_kullaniliyor_mu(tablo, telefon, haric_id):
            raise IsKuraliHatasi("Bu telefon numarası başka bir kayıtta kullanılıyor.")

    def antrenorler(self, arama=""):
        return self._db.antrenorleri_listele(arama)

    def antrenor_ekle(self, ad, soyad, telefon, uzmanlik):
        antrenor = Antrenor(ad, soyad, telefon, uzmanlik)
        self._telefon_kontrol("antrenorler", antrenor.telefon)
        return self._db.antrenor_ekle(antrenor)

    def antrenor_guncelle(self, antrenor_id, ad, soyad, telefon, uzmanlik):
        antrenor = Antrenor(ad, soyad, telefon, uzmanlik, antrenor_id=antrenor_id)
        self._telefon_kontrol("antrenorler", antrenor.telefon, haric_id=antrenor_id)
        self._db.antrenor_guncelle(antrenor)

    def antrenor_sil(self, antrenor_id):
        ders_sayisi = self._db.antrenorun_ders_sayisi(antrenor_id)
        if ders_sayisi:
            raise IsKuraliHatasi(
                f"Bu antrenörün {ders_sayisi} dersi var. Önce dersleri silin veya başka "
                "bir antrenöre verin.")
        self._db.antrenor_sil(antrenor_id)

    def dersler(self, arama=""):
        return self._db.dersleri_listele(arama)

    def ders_ekle(self, ad, antrenor_secimi, gun, saat, kontenjan):
        ders = Ders(ad, secimden_id(antrenor_secimi, "antrenör"), gun, saat, kontenjan)
        self._ders_kontrol(ders)
        return self._db.ders_ekle(ders)

    def ders_guncelle(self, ders_id, ad, antrenor_secimi, gun, saat, kontenjan):
        ders = Ders(ad, secimden_id(antrenor_secimi, "antrenör"), gun, saat, kontenjan,
                    ders_id=ders_id)
        self._ders_kontrol(ders)
        mevcut = self._db.ders_getir(ders_id)
        if mevcut and ders.kontenjan < mevcut.kayitli_sayisi:
            raise IsKuraliHatasi(
                f"Bu derse {mevcut.kayitli_sayisi} kişi kayıtlı; kontenjan bundan az olamaz.")
        self._db.ders_guncelle(ders)

    def ders_sil(self, ders_id):
        self._db.ders_sil(ders_id)

    def _ders_kontrol(self, ders):
        if self._db.antrenor_getir(ders.antrenor_id) is None:
            raise IsKuraliHatasi("Seçilen antrenör bulunamadı.")
        if self._db.antrenor_bu_saatte_mesgul_mu(ders.antrenor_id, ders.gun, ders.saat, ders.id):
            raise IsKuraliHatasi(
                f"Antrenörün {ders.gun} {ders.saat} saatinde zaten bir dersi var.")

    def kayitlar(self, arama=""):
        return self._db.kayitlari_listele(arama)

    def kayit_ekle(self, uye_secimi, ders_secimi, tarih):
        kayit = DersKaydi(secimden_id(uye_secimi, "üye"), secimden_id(ders_secimi, "ders"), tarih)
        self._kayit_kontrol(kayit)
        return self._db.kayit_ekle(kayit)

    def kayit_guncelle(self, kayit_id, uye_secimi, ders_secimi, tarih):
        kayit = DersKaydi(secimden_id(uye_secimi, "üye"), secimden_id(ders_secimi, "ders"),
                          tarih, kayit_id=kayit_id)
        self._kayit_kontrol(kayit)
        self._db.kayit_guncelle(kayit)

    def kayit_sil(self, kayit_id):
        self._db.kayit_sil(kayit_id)

    def _kayit_kontrol(self, kayit):
        uye = self._db.uye_getir(kayit.uye_id)
        ders = self._db.ders_getir(kayit.ders_id)
        if uye is None or ders is None:
            raise IsKuraliHatasi("Seçilen üye veya ders bulunamadı. Listeyi yenileyin.")
        if not uye.aktif_mi(kayit.kayit_tarihi):
            raise IsKuraliHatasi(
                f"{uye.tam_ad} adlı üyenin üyeliği {uye.bitis_tarihi} tarihinde bitmiş. "
                "Derse kayıt için önce üyeliği yenileyin.")
        if self._db.kayit_var_mi(uye.id, ders.id, kayit.id):
            raise IsKuraliHatasi(f"{uye.tam_ad} zaten '{ders.ad}' dersine kayıtlı.")
        if kayit.id is None or not self._ayni_derste_mi(kayit):
            if ders.dolu_mu():
                raise IsKuraliHatasi(
                    f"'{ders.ad}' dersinin kontenjanı ({ders.kontenjan} kişi) dolu.")

    def _ayni_derste_mi(self, kayit):
        eski = self._db.kayit_getir(kayit.id)
        return eski is not None and eski.ders_id == kayit.ders_id
