-- =====================================================================
-- RawFit - Spor Salonu Takip - Veri tabanı betiği (SQLite)
-- MBP 207 Görsel Programlama Dönem Sonu Projesi
-- Uygulama bu tabloları ilk açılışta database/veritabani.py içinde
-- otomatik oluşturur; bu dosya inceleme ve elle kurulum içindir.
-- =====================================================================

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- 1) TABLOLAR
--    paketler 1 --- N uyeler            (uyeler.paket_id)
--    antrenorler 1 --- N dersler        (dersler.antrenor_id)
--    uyeler N --- N dersler             (ders_kayitlari ara tablosu)
-- ---------------------------------------------------------------------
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

-- ---------------------------------------------------------------------
-- 2) ÖRNEK VERİ
-- ---------------------------------------------------------------------
INSERT INTO paketler (id, ad, sure_ay, ucret) VALUES
    (1, 'Aylık', 1, 1500),
    (2, '3 Aylık', 3, 4000),
    (3, '6 Aylık', 6, 7200),
    (4, 'Yıllık', 12, 12000);

INSERT INTO antrenorler (id, ad, soyad, telefon, uzmanlik) VALUES
    (1, 'Selin', 'Aydın', '05321112233', 'Yoga ve Pilates'),
    (2, 'Mert', 'Kaya', '05334445566', 'Fitness'),
    (3, 'Deniz', 'Öztürk', '05357778899', 'Spinning'),
    (4, 'Can', 'Yurt', '05362223344', 'Kickboks'),
    (5, 'Ebru', 'Taş', '05373334455', 'Zumba ve Dans'),
    (6, 'Oğuz', 'Kılıç', '05384445566', 'CrossFit'),
    (7, 'Melis', 'Ateş', '05395556677', 'Fonksiyonel Antrenman');

INSERT INTO uyeler (id, ad, soyad, telefon, eposta, paket_id, baslangic_tarihi, bitis_tarihi) VALUES
    (1, 'Ayşe', 'Demir', '05401234567', 'ayse.demir@ornek.com', 2, '2026-11-15', '2027-02-15'),
    (2, 'Burak', 'Şahin', '05412345678', NULL, 1, '2026-11-25', '2026-12-25'),
    (3, 'Ceren', 'Yıldız', '05423456789', 'ceren@ornek.com', 4, '2026-08-27', '2027-08-27'),
    (4, 'Emre', 'Çelik', '05434567890', NULL, 1, '2026-10-21', '2026-11-21'),
    (5, 'Gizem', 'Arslan', '05445678901', 'gizem.a@ornek.com', 3, '2026-10-06', '2027-04-06'),
    (6, 'Hakan', 'Koç', '05456789012', NULL, 2, '2026-09-11', '2026-12-11'),
    (7, 'İrem', 'Polat', '05467890123', 'irem.polat@ornek.com', 1, '2026-11-10', '2026-12-10'),
    (8, 'Kaan', 'Erdem', '05478901234', NULL, 4, '2026-11-30', '2027-11-30'),
    (9, 'Zeynep', 'Aksoy', '05489012345', 'zeynep.aksoy@ornek.com', 3, '2026-11-20', '2027-05-20'),
    (10, 'Mehmet', 'Yılmaz', '05490123456', NULL, 2, '2026-10-26', '2027-01-26'),
    (11, 'Esra', 'Güneş', '05301122334', 'esra.gunes@ornek.com', 1, '2026-12-02', '2027-01-02'),
    (12, 'Onur', 'Bulut', '05312233445', NULL, 4, '2026-05-19', '2027-05-19'),
    (13, 'Buse', 'Karaca', '05323344556', 'buse.k@ornek.com', 1, '2026-09-26', '2026-10-26'),
    (14, 'Cem', 'Aktaş', '05334455667', NULL, 2, '2026-11-05', '2027-02-05'),
    (15, 'Derya', 'Kurt', '05345566778', 'derya.kurt@ornek.com', 3, '2026-08-07', '2027-02-07'),
    (16, 'Furkan', 'Doğan', '05356677889', NULL, 1, '2026-11-07', '2026-12-07'),
    (17, 'Nazlı', 'Öz', '05367788990', 'nazli.oz@ornek.com', 4, '2026-01-09', '2027-01-09'),
    (18, 'Tolga', 'Sarı', '05378899001', NULL, 2, '2026-08-27', '2026-11-27'),
    (19, 'Ece', 'Tekin', '05389900112', 'ece.tekin@ornek.com', 1, '2026-11-23', '2026-12-23'),
    (20, 'Barış', 'Uçar', '05391011223', NULL, 3, '2026-10-21', '2027-04-21'),
    (21, 'Pınar', 'Acar', '05502122334', 'pinar.acar@ornek.com', 2, '2026-11-28', '2027-02-28'),
    (22, 'Serkan', 'Ekinci', '05513233445', NULL, 4, '2026-10-06', '2027-10-06'),
    (23, 'Dilara', 'Kaplan', '05524344556', 'dilara.kaplan@ornek.com', 1, '2026-11-17', '2026-12-17'),
    (24, 'Yusuf', 'Er', '05535455667', NULL, 3, '2026-06-13', '2026-12-13');

INSERT INTO dersler (id, ad, antrenor_id, gun, saat, kontenjan) VALUES
    (1, 'Sabah Yogası', 1, 'Pazartesi', '08:00', 12),
    (2, 'Pilates', 1, 'Çarşamba', '18:30', 10),
    (3, 'Fonksiyonel Antrenman', 7, 'Salı', '19:00', 15),
    (4, 'Spinning', 3, 'Perşembe', '20:00', 8),
    (5, 'Hafta Sonu HIIT', 2, 'Cumartesi', '11:00', 4),
    (6, 'Kickboks', 4, 'Pazartesi', '20:00', 12),
    (7, 'Zumba', 5, 'Cuma', '19:00', 20),
    (8, 'CrossFit', 6, 'Çarşamba', '07:30', 10),
    (9, 'Ağırlık Antrenmanı', 2, 'Salı', '18:00', 8),
    (10, 'Akşam Pilatesi', 1, 'Cuma', '18:00', 10);

INSERT INTO ders_kayitlari (id, uye_id, ders_id, kayit_tarihi) VALUES
    (1, 5, 4, '2026-10-26'),
    (2, 12, 1, '2026-10-27'),
    (3, 24, 3, '2026-10-27'),
    (4, 17, 5, '2026-10-28'),
    (5, 6, 1, '2026-10-30'),
    (6, 10, 10, '2026-10-30'),
    (7, 12, 2, '2026-10-30'),
    (8, 15, 2, '2026-10-30'),
    (9, 10, 5, '2026-10-31'),
    (10, 12, 4, '2026-11-04'),
    (11, 24, 2, '2026-11-04'),
    (12, 3, 2, '2026-11-08'),
    (13, 18, 8, '2026-11-09'),
    (14, 6, 10, '2026-11-10'),
    (15, 14, 4, '2026-11-10'),
    (16, 16, 6, '2026-11-12'),
    (17, 14, 3, '2026-11-13'),
    (18, 20, 6, '2026-11-13'),
    (19, 20, 10, '2026-11-15'),
    (20, 22, 1, '2026-11-16'),
    (21, 7, 1, '2026-11-18'),
    (22, 4, 2, '2026-11-20'),
    (23, 16, 9, '2026-11-20'),
    (24, 23, 1, '2026-11-21'),
    (25, 1, 3, '2026-11-23'),
    (26, 19, 2, '2026-11-23'),
    (27, 23, 7, '2026-11-24'),
    (28, 18, 7, '2026-11-25'),
    (29, 18, 6, '2026-11-26'),
    (30, 23, 8, '2026-11-26'),
    (31, 5, 10, '2026-11-28'),
    (32, 17, 2, '2026-11-28'),
    (33, 21, 10, '2026-11-28'),
    (34, 10, 3, '2026-11-29'),
    (35, 2, 2, '2026-11-30'),
    (36, 22, 8, '2026-12-01'),
    (37, 2, 9, '2026-12-02'),
    (38, 5, 7, '2026-12-02'),
    (39, 8, 5, '2026-12-02'),
    (40, 9, 9, '2026-12-02'),
    (41, 1, 1, '2026-12-03'),
    (42, 21, 2, '2026-12-04'),
    (43, 2, 10, '2026-12-05'),
    (44, 11, 6, '2026-12-05');
-- ---------------------------------------------------------------------
-- 3) UYGULAMANIN KULLANDIĞI TEMEL SORGULAR
--    Uygulamada ? yerine Python'dan parametre gönderilir.
-- ---------------------------------------------------------------------

-- Üye listesi (paket adıyla birlikte) ve ad/telefona göre arama
SELECT u.*, p.ad AS paket_adi
FROM uyeler u
JOIN paketler p ON p.id = u.paket_id
WHERE u.ad || ' ' || u.soyad LIKE '%Ayşe%' OR u.telefon LIKE '%Ayşe%'
ORDER BY u.id;

-- Ders listesi: antrenör adı ve kayıtlı kişi sayısı (doluluk)
SELECT d.*, a.ad || ' ' || a.soyad AS antrenor_adi,
       (SELECT COUNT(*) FROM ders_kayitlari k WHERE k.ders_id = d.id) AS kayitli_sayisi
FROM dersler d
JOIN antrenorler a ON a.id = d.antrenor_id
ORDER BY d.id;

-- Ders kayıtları: hangi üye hangi derse yazılmış
SELECT k.*, u.ad || ' ' || u.soyad AS uye_adi,
       d.ad || ' (' || d.gun || ' ' || d.saat || ')' AS ders_adi
FROM ders_kayitlari k
JOIN uyeler u  ON u.id = k.uye_id
JOIN dersler d ON d.id = k.ders_id
ORDER BY k.kayit_tarihi DESC;

-- İş kuralı kontrolleri
SELECT COUNT(*) FROM uyeler  WHERE paket_id = 1;        -- paket silinebilir mi?
SELECT COUNT(*) FROM dersler WHERE antrenor_id = 2;     -- antrenör silinebilir mi?
SELECT id FROM dersler
WHERE antrenor_id = 2 AND gun = 'Salı' AND saat = '19:00';  -- saat çakışması var mı?
SELECT id FROM ders_kayitlari WHERE uye_id = 1 AND ders_id = 2;  -- zaten kayıtlı mı?

-- Ekle / güncelle / sil örnekleri
INSERT INTO uyeler (ad, soyad, telefon, eposta, paket_id, baslangic_tarihi, bitis_tarihi)
VALUES ('Zeynep', 'Kara', '05551234567', NULL, 1, '2026-12-05', '2027-01-05');
UPDATE uyeler SET paket_id = 2, bitis_tarihi = '2027-03-05' WHERE telefon = '05551234567';
DELETE FROM uyeler WHERE telefon = '05551234567';  -- ders kayıtları CASCADE ile silinir
