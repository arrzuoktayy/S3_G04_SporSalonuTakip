import unittest
from datetime import date, datetime

from models.dogrulama import (
    isim_dogrula,
    ondalik_dogrula,
    saat_dogrula,
    tarih_coz,
    telefon_dogrula,
)
from models.hatalar import DogrulamaHatasi
from models.uye import Uye


class ModelTestleri(unittest.TestCase):
    def test_ucret_sonlu_olmali(self):
        self.assertEqual(ondalik_dogrula("125,50", "Ücret"), 125.5)
        for deger in ("nan", "inf"):
            with self.subTest(deger=deger):
                with self.assertRaises(DogrulamaHatasi):
                    ondalik_dogrula(deger, "Ücret")
    def test_datetime_degerinden_tarih_alir(self):
        deger = datetime(2026, 12, 19, 14, 30)
        self.assertEqual(tarih_coz(deger), date(2026, 12, 19))

    def test_gecersiz_saatleri_reddeder(self):
        self.assertEqual(saat_dogrula("09:30"), "09:30")

        for deger in ("24:00", "0９:30"):
            with self.subTest(deger=deger):
                with self.assertRaises(DogrulamaHatasi):
                    saat_dogrula(deger)

    def test_uyelik_tarih_araliginda_aktif(self):
        uye = Uye("Ayşe", "Yılmaz", "5551234567", "", 1,
                  "2026-12-20", "2026-12-31")

        self.assertFalse(uye.aktif_mi(date(2026, 12, 19)))
        self.assertTrue(uye.aktif_mi(date(2026, 12, 20)))
        self.assertTrue(uye.aktif_mi(date(2026, 12, 31)))
        self.assertFalse(uye.aktif_mi(date(2027, 1, 1)))

    def test_ad_en_az_bir_harf_icermeli(self):
        self.assertEqual(isim_dogrula("Jean-Luc", "Ad"), "Jean-Luc")
        with self.assertRaises(DogrulamaHatasi):
            isim_dogrula("---", "Ad")

    def test_telefon_yalnizca_0_9_rakamlarini_kabul_eder(self):
        self.assertEqual(telefon_dogrula("555 123-4567"), "5551234567")
        with self.assertRaises(DogrulamaHatasi):
            telefon_dogrula("５５５１２３４５６７")