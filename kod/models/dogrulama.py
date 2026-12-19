import calendar
import math
import re
from datetime import date, datetime

from models.hatalar import DogrulamaHatasi

TARIH_BICIMI = "%Y-%m-%d"
GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

_ISIM_DESENI = re.compile(r"^[A-Za-zÇĞİÖŞÜçğıöşü .'-]+$")
_EPOSTA_DESENI = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
_SAAT_DESENI = re.compile(r"^([01][0-9]|2[0-3]):[0-5][0-9]$")


def metin_dogrula(deger, alan_adi, en_fazla=50):
    deger = str(deger or "").strip()
    if not deger:
        raise DogrulamaHatasi(f"{alan_adi} boş bırakılamaz.")
    if len(deger) > en_fazla:
        raise DogrulamaHatasi(f"{alan_adi} en fazla {en_fazla} karakter olabilir.")
    return deger


def isim_dogrula(deger, alan_adi):
    deger = metin_dogrula(deger, alan_adi)
    if not _ISIM_DESENI.match(deger) or not any(karakter.isalpha() for karakter in deger):
        raise DogrulamaHatasi(
            f"{alan_adi} en az bir harf içermeli ve yalnızca geçerli karakterler kullanılmalıdır."
        )
    return deger


def telefon_dogrula(deger):
    rakamlar = str(deger or "").replace(" ", "").replace("-", "")
    if not re.fullmatch(r"[0-9]{10,11}", rakamlar):
        raise DogrulamaHatasi("Telefon 10 veya 11 haneli olmalı ve yalnızca rakam içermelidir.")
    return rakamlar


def eposta_dogrula(deger):
    deger = str(deger or "").strip()
    if deger and not _EPOSTA_DESENI.match(deger):
        raise DogrulamaHatasi("E-posta adresi geçerli görünmüyor (örn. ad@ornek.com).")
    return deger


def tam_sayi_dogrula(deger, alan_adi, en_az, en_cok):
    try:
        sayi = int(str(deger).strip())
    except (TypeError, ValueError):
        raise DogrulamaHatasi(f"{alan_adi} bir tam sayı olmalıdır.")
    if not en_az <= sayi <= en_cok:
        raise DogrulamaHatasi(f"{alan_adi} {en_az} ile {en_cok} arasında olmalıdır.")
    return sayi


def ondalik_dogrula(deger, alan_adi, en_az=0.0):
    try:
        sayi = float(str(deger).strip().replace(",", "."))
    except (TypeError, ValueError):
        raise DogrulamaHatasi(f"{alan_adi} sayısal bir değer olmalıdır.")
    if not math.isfinite(sayi):
        raise DogrulamaHatasi(f"{alan_adi} sonlu bir sayı olmalıdır.")
    if sayi <= en_az:
        raise DogrulamaHatasi(f"{alan_adi} {en_az:g} değerinden büyük olmalıdır.")
    return round(sayi, 2)


def tarih_coz(deger, alan_adi="Tarih"):
    if isinstance(deger, datetime):
        return deger.date()
    if isinstance(deger, date):
        return deger
    try:
        return datetime.strptime(str(deger).strip(), TARIH_BICIMI).date()
    except ValueError:
        raise DogrulamaHatasi(f"{alan_adi} YYYY-AA-GG biçiminde olmalıdır (örn. 2026-12-21).")


def saat_dogrula(deger):
    deger = str(deger or "").strip()
    if not _SAAT_DESENI.match(deger):
        raise DogrulamaHatasi("Saat SS:DD biçiminde olmalıdır (örn. 18:30).")
    return deger


def gun_dogrula(deger):
    deger = str(deger or "").strip()
    if deger not in GUNLER:
        raise DogrulamaHatasi("Lütfen listeden bir gün seçin.")
    return deger


def ay_ekle(baslangic, ay_sayisi):
    toplam_ay = baslangic.month - 1 + ay_sayisi
    yil = baslangic.year + toplam_ay // 12
    ay = toplam_ay % 12 + 1
    gun = min(baslangic.day, calendar.monthrange(yil, ay)[1])
    return date(yil, ay, gun)


def secimden_id(deger, alan_adi):
    metin = str(deger or "").strip()
    if not metin:
        raise DogrulamaHatasi(f"Lütfen bir {alan_adi} seçin.")
    try:
        return int(metin.split(" - ")[0])
    except ValueError:
        raise DogrulamaHatasi(f"Geçersiz {alan_adi} seçimi.")