import sqlite3
from datetime import date, timedelta

from models.antrenor import Antrenor
from models.ders import Ders
from models.ders_kaydi import DersKaydi
from models.paket import UyelikPaketi
from models.uye import Uye

SEMA = """
CREATE TABLE IF NOT EXISTS paketler (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ad       TEXT    NOT NULL UNIQUE,
    sure_ay  INTEGER NOT NULL CHECK (sure_ay BETWEEN 1 AND 24),
    ucret    REAL    NOT NULL CHECK (ucret > 0)
);

CREATE TABLE IF NOT EXISTS uyeler (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    ad                TEXT    NOT NULL,
    soyad             TEXT    NOT NULL,
    telefon           TEXT    NOT NULL UNIQUE,
    eposta            TEXT,
    paket_id          INTEGER NOT NULL,
    baslangic_tarihi  TEXT    NOT NULL,
    bitis_tarihi      TEXT    NOT NULL,
    FOREIGN KEY (paket_id) REFERENCES paketler(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS antrenorler (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    ad        TEXT NOT NULL,
    soyad     TEXT NOT NULL,
    telefon   TEXT NOT NULL UNIQUE,
    uzmanlik  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS dersler (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    ad           TEXT    NOT NULL,
    antrenor_id  INTEGER NOT NULL,
    gun          TEXT    NOT NULL,
    saat         TEXT    NOT NULL,
    kontenjan    INTEGER NOT NULL CHECK (kontenjan > 0),
    FOREIGN KEY (antrenor_id) REFERENCES antrenorler(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS ders_kayitlari (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    uye_id        INTEGER NOT NULL,
    ders_id       INTEGER NOT NULL,
    kayit_tarihi  TEXT    NOT NULL,
    UNIQUE (uye_id, ders_id),
    FOREIGN KEY (uye_id)  REFERENCES uyeler(id)  ON DELETE CASCADE,
    FOREIGN KEY (ders_id) REFERENCES dersler(id) ON DELETE CASCADE
);
"""


class VeriTabani:
    def __init__(self, dosya_yolu):
        self._dosya_yolu = dosya_yolu
        self._baglanti = sqlite3.connect(dosya_yolu)
        self._baglanti.row_factory = sqlite3.Row
        self._baglanti.execute("PRAGMA foreign_keys = ON")  # sqlite'ta FK kontrolü varsayılan kapalı
        self._baglanti.executescript(SEMA)
        if self.kayit_sayisi("paketler") == 0:
            self._ornek_veri_ekle()

    def _calistir(self, sql, parametreler=()):
        with self._baglanti:
            imlec = self._baglanti.execute(sql, parametreler)
        return imlec

    def _hepsini_getir(self, sql, parametreler=()):
        return self._baglanti.execute(sql, parametreler).fetchall()

    def _birini_getir(self, sql, parametreler=()):
        return self._baglanti.execute(sql, parametreler).fetchone()

    def kayit_sayisi(self, tablo):
        if tablo not in ("paketler", "uyeler", "antrenorler", "dersler", "ders_kayitlari"):
            raise ValueError("Bilinmeyen tablo")
        return self._birini_getir(f"SELECT COUNT(*) AS n FROM {tablo}")["n"]

    def kapat(self):
        self._baglanti.close()

    def paket_ekle(self, paket):
        imlec = self._calistir(
            "INSERT INTO paketler (ad, sure_ay, ucret) VALUES (?, ?, ?)",
            paket.veritabani_degerleri())
        paket.id = imlec.lastrowid
        return paket.id

    def paketleri_listele(self, arama=""):
        satirlar = self._hepsini_getir(
            "SELECT * FROM paketler WHERE ad LIKE ? ORDER BY sure_ay", (f"%{arama}%",))
        return [UyelikPaketi.satirdan(s) for s in satirlar]

    def paket_getir(self, paket_id):
        satir = self._birini_getir("SELECT * FROM paketler WHERE id = ?", (paket_id,))
        return UyelikPaketi.satirdan(satir) if satir else None

    def paket_guncelle(self, paket):
        self._calistir("UPDATE paketler SET ad = ?, sure_ay = ?, ucret = ? WHERE id = ?",
                       paket.veritabani_degerleri() + (paket.id,))

    def paket_sil(self, paket_id):
        self._calistir("DELETE FROM paketler WHERE id = ?", (paket_id,))

    def paketi_kullanan_uye_sayisi(self, paket_id):
        return self._birini_getir(
            "SELECT COUNT(*) AS n FROM uyeler WHERE paket_id = ?", (paket_id,))["n"]

    _UYE_SORGUSU = """
        SELECT u.*, p.ad AS paket_adi
        FROM uyeler u
        JOIN paketler p ON p.id = u.paket_id
    """

    def uye_ekle(self, uye):
        imlec = self._calistir(
            """INSERT INTO uyeler (ad, soyad, telefon, eposta, paket_id,
                                   baslangic_tarihi, bitis_tarihi)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            uye.veritabani_degerleri())
        uye.id = imlec.lastrowid
        return uye.id

    def uyeleri_listele(self, arama=""):
        desen = f"%{arama}%"
        satirlar = self._hepsini_getir(
            self._UYE_SORGUSU + """
            WHERE u.ad || ' ' || u.soyad LIKE ? OR u.telefon LIKE ?
            ORDER BY u.id""", (desen, desen))
        return [Uye.satirdan(s) for s in satirlar]

    def uye_getir(self, uye_id):
        satir = self._birini_getir(self._UYE_SORGUSU + " WHERE u.id = ?", (uye_id,))
        return Uye.satirdan(satir) if satir else None

    def uye_guncelle(self, uye):
        self._calistir(
            """UPDATE uyeler SET ad = ?, soyad = ?, telefon = ?, eposta = ?, paket_id = ?,
                                 baslangic_tarihi = ?, bitis_tarihi = ?
               WHERE id = ?""",
            uye.veritabani_degerleri() + (uye.id,))

    def uye_sil(self, uye_id):
        self._calistir("DELETE FROM uyeler WHERE id = ?", (uye_id,))

    def telefon_kullaniliyor_mu(self, tablo, telefon, haric_id=None):
        if tablo not in ("uyeler", "antrenorler"):
            raise ValueError("Bilinmeyen tablo")
        satir = self._birini_getir(
            f"SELECT id FROM {tablo} WHERE telefon = ? AND id != ?",
            (telefon, haric_id or 0))
        return satir is not None

    def antrenor_ekle(self, antrenor):
        imlec = self._calistir(
            "INSERT INTO antrenorler (ad, soyad, telefon, uzmanlik) VALUES (?, ?, ?, ?)",
            antrenor.veritabani_degerleri())
        antrenor.id = imlec.lastrowid
        return antrenor.id

    def antrenorleri_listele(self, arama=""):
        desen = f"%{arama}%"
        satirlar = self._hepsini_getir(
            """SELECT * FROM antrenorler
               WHERE ad || ' ' || soyad LIKE ? OR uzmanlik LIKE ?
               ORDER BY id""", (desen, desen))
        return [Antrenor.satirdan(s) for s in satirlar]

    def antrenor_getir(self, antrenor_id):
        satir = self._birini_getir("SELECT * FROM antrenorler WHERE id = ?", (antrenor_id,))
        return Antrenor.satirdan(satir) if satir else None

    def antrenor_guncelle(self, antrenor):
        self._calistir(
            "UPDATE antrenorler SET ad = ?, soyad = ?, telefon = ?, uzmanlik = ? WHERE id = ?",
            antrenor.veritabani_degerleri() + (antrenor.id,))

    def antrenor_sil(self, antrenor_id):
        self._calistir("DELETE FROM antrenorler WHERE id = ?", (antrenor_id,))

    def antrenorun_ders_sayisi(self, antrenor_id):
        return self._birini_getir(
            "SELECT COUNT(*) AS n FROM dersler WHERE antrenor_id = ?", (antrenor_id,))["n"]

    _DERS_SORGUSU = """
        SELECT d.*, a.ad || ' ' || a.soyad AS antrenor_adi,
               (SELECT COUNT(*) FROM ders_kayitlari k WHERE k.ders_id = d.id) AS kayitli_sayisi
        FROM dersler d
        JOIN antrenorler a ON a.id = d.antrenor_id
    """

    def ders_ekle(self, ders):
        imlec = self._calistir(
            "INSERT INTO dersler (ad, antrenor_id, gun, saat, kontenjan) VALUES (?, ?, ?, ?, ?)",
            ders.veritabani_degerleri())
        ders.id = imlec.lastrowid
        return ders.id

    def dersleri_listele(self, arama=""):
        desen = f"%{arama}%"
        satirlar = self._hepsini_getir(
            self._DERS_SORGUSU + """
            WHERE d.ad LIKE ? OR d.gun LIKE ? OR a.ad || ' ' || a.soyad LIKE ?
            ORDER BY d.id""", (desen, desen, desen))
        return [Ders.satirdan(s) for s in satirlar]

    def ders_getir(self, ders_id):
        satir = self._birini_getir(self._DERS_SORGUSU + " WHERE d.id = ?", (ders_id,))
        return Ders.satirdan(satir) if satir else None

    def ders_guncelle(self, ders):
        self._calistir(
            """UPDATE dersler SET ad = ?, antrenor_id = ?, gun = ?, saat = ?, kontenjan = ?
               WHERE id = ?""",
            ders.veritabani_degerleri() + (ders.id,))

    def ders_sil(self, ders_id):
        self._calistir("DELETE FROM dersler WHERE id = ?", (ders_id,))

    def antrenor_bu_saatte_mesgul_mu(self, antrenor_id, gun, saat, haric_ders_id=None):
        satir = self._birini_getir(
            """SELECT id FROM dersler
               WHERE antrenor_id = ? AND gun = ? AND saat = ? AND id != ?""",
            (antrenor_id, gun, saat, haric_ders_id or 0))
        return satir is not None

    _KAYIT_SORGUSU = """
        SELECT k.*, u.ad || ' ' || u.soyad AS uye_adi,
               d.ad || ' (' || d.gun || ' ' || d.saat || ')' AS ders_adi
        FROM ders_kayitlari k
        JOIN uyeler u  ON u.id = k.uye_id
        JOIN dersler d ON d.id = k.ders_id
    """

    def kayit_ekle(self, kayit):
        imlec = self._calistir(
            "INSERT INTO ders_kayitlari (uye_id, ders_id, kayit_tarihi) VALUES (?, ?, ?)",
            kayit.veritabani_degerleri())
        kayit.id = imlec.lastrowid
        return kayit.id

    def kayitlari_listele(self, arama=""):
        desen = f"%{arama}%"
        satirlar = self._hepsini_getir(
            self._KAYIT_SORGUSU + """
            WHERE u.ad || ' ' || u.soyad LIKE ? OR d.ad LIKE ?
            ORDER BY k.kayit_tarihi DESC, k.id DESC""", (desen, desen))
        return [DersKaydi.satirdan(s) for s in satirlar]

    def kayit_getir(self, kayit_id):
        satir = self._birini_getir(self._KAYIT_SORGUSU + " WHERE k.id = ?", (kayit_id,))
        return DersKaydi.satirdan(satir) if satir else None

    def kayit_guncelle(self, kayit):
        self._calistir(
            "UPDATE ders_kayitlari SET uye_id = ?, ders_id = ?, kayit_tarihi = ? WHERE id = ?",
            kayit.veritabani_degerleri() + (kayit.id,))

    def kayit_sil(self, kayit_id):
        self._calistir("DELETE FROM ders_kayitlari WHERE id = ?", (kayit_id,))

    def kayit_var_mi(self, uye_id, ders_id, haric_kayit_id=None):
        satir = self._birini_getir(
            "SELECT id FROM ders_kayitlari WHERE uye_id = ? AND ders_id = ? AND id != ?",
            (uye_id, ders_id, haric_kayit_id or 0))
        return satir is not None

    def _ornek_veri_ekle(self):
        bugun = date.today()
        paketler = [UyelikPaketi("Aylık", 1, 1500), UyelikPaketi("3 Aylık", 3, 4000),
                    UyelikPaketi("6 Aylık", 6, 7200), UyelikPaketi("Yıllık", 12, 12000)]
        for p in paketler:
            self.paket_ekle(p)

        antrenorler = [Antrenor("Selin", "Aydın", "05321112233", "Yoga ve Pilates"),
                       Antrenor("Mert", "Kaya", "05334445566", "Fitness"),
                       Antrenor("Deniz", "Öztürk", "05357778899", "Spinning"),
                       Antrenor("Can", "Yurt", "05362223344", "Kickboks"),
                       Antrenor("Ebru", "Taş", "05373334455", "Zumba ve Dans"),
                       Antrenor("Oğuz", "Kılıç", "05384445566", "CrossFit"),
                       Antrenor("Melis", "Ateş", "05395556677", "Fonksiyonel Antrenman")]
        for a in antrenorler:
            self.antrenor_ekle(a)

        uyeler = [("Ayşe", "Demir", "05401234567", "ayse.demir@ornek.com", 1, 20),
                  ("Burak", "Şahin", "05412345678", "", 0, 10),
                  ("Ceren", "Yıldız", "05423456789", "ceren@ornek.com", 3, 100),
                  ("Emre", "Çelik", "05434567890", "", 0, 45),
                  ("Gizem", "Arslan", "05445678901", "gizem.a@ornek.com", 2, 60),
                  ("Hakan", "Koç", "05456789012", "", 1, 85),
                  ("İrem", "Polat", "05467890123", "irem.polat@ornek.com", 0, 25),
                  ("Kaan", "Erdem", "05478901234", "", 3, 5),
                  ("Zeynep", "Aksoy", "05489012345", "zeynep.aksoy@ornek.com", 2, 15),
                  ("Mehmet", "Yılmaz", "05490123456", "", 1, 40),
                  ("Esra", "Güneş", "05301122334", "esra.gunes@ornek.com", 0, 3),
                  ("Onur", "Bulut", "05312233445", "", 3, 200),
                  ("Buse", "Karaca", "05323344556", "buse.k@ornek.com", 0, 70),
                  ("Cem", "Aktaş", "05334455667", "", 1, 30),
                  ("Derya", "Kurt", "05345566778", "derya.kurt@ornek.com", 2, 120),
                  ("Furkan", "Doğan", "05356677889", "", 0, 28),
                  ("Nazlı", "Öz", "05367788990", "nazli.oz@ornek.com", 3, 330),
                  ("Tolga", "Sarı", "05378899001", "", 1, 100),
                  ("Ece", "Tekin", "05389900112", "ece.tekin@ornek.com", 0, 12),
                  ("Barış", "Uçar", "05391011223", "", 2, 45),
                  ("Pınar", "Acar", "05502122334", "pinar.acar@ornek.com", 1, 7),
                  ("Serkan", "Ekinci", "05513233445", "", 3, 60),
                  ("Dilara", "Kaplan", "05524344556", "dilara.kaplan@ornek.com", 0, 18),
                  ("Yusuf", "Er", "05535455667", "", 2, 175)]
        for ad, soyad, tel, eposta, paket_sira, gun_once in uyeler:
            baslangic = bugun - timedelta(days=gun_once)
            uye = Uye(ad, soyad, tel, eposta, None, baslangic)
            uye.uyelik_baslat(paketler[paket_sira])
            self.uye_ekle(uye)

        dersler = [Ders("Sabah Yogası", 1, "Pazartesi", "08:00", 12),
                   Ders("Pilates", 1, "Çarşamba", "18:30", 10),
                   Ders("Fonksiyonel Antrenman", 7, "Salı", "19:00", 15),
                   Ders("Spinning", 3, "Perşembe", "20:00", 8),
                   Ders("Hafta Sonu HIIT", 2, "Cumartesi", "11:00", 4),
                   Ders("Kickboks", 4, "Pazartesi", "20:00", 12),
                   Ders("Zumba", 5, "Cuma", "19:00", 20),
                   Ders("CrossFit", 6, "Çarşamba", "07:30", 10),
                   Ders("Ağırlık Antrenmanı", 2, "Salı", "18:00", 8),
                   Ders("Akşam Pilatesi", 1, "Cuma", "18:00", 10)]
        for d in dersler:
            self.ders_ekle(d)

        kayitlar = [(5, 4, 40), (12, 1, 39), (24, 3, 39), (17, 5, 38), (6, 1, 36),
                    (10, 10, 36), (12, 2, 36), (15, 2, 36), (10, 5, 35), (12, 4, 31),
                    (24, 2, 31), (3, 2, 27), (18, 8, 26), (6, 10, 25), (14, 4, 25),
                    (16, 6, 23), (14, 3, 22), (20, 6, 22), (20, 10, 20), (22, 1, 19),
                    (7, 1, 17), (4, 2, 15), (16, 9, 15), (23, 1, 14), (1, 3, 12),
                    (19, 2, 12), (23, 7, 11), (18, 7, 10), (18, 6, 9), (23, 8, 9),
                    (5, 10, 7), (17, 2, 7), (21, 10, 7), (10, 3, 6), (2, 2, 5),
                    (22, 8, 4), (2, 9, 3), (5, 7, 3), (8, 5, 3), (9, 9, 3),
                    (1, 1, 2), (21, 2, 1), (2, 10, 0), (11, 6, 0)]
        for uye_id, ders_id, gun_once in kayitlar:
            self.kayit_ekle(DersKaydi(uye_id, ders_id, bugun - timedelta(days=gun_once)))

    def __repr__(self):
        return f"VeriTabani({self._dosya_yolu!r})"
