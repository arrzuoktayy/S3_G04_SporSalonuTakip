# RawFit - Spor Salonu Takip

MBP 207 Görsel Programlama dersi dönem sonu projesi. Section 3, Grup 04.

## Grup üyeleri ve görev dağılımı

| Üye | Öğrenci no | GitHub kullanıcı adı | Sorumlu olduğu dosyalar / sınıflar |
|---|---|---|---|
| Elif Karataş | 20252425219 | elfwsd35 | Veri tabanı katmanı: `database/veritabani.py` (**VeriTabani**), `models/paket.py` (**UyelikPaketi**), `models/ders_kaydi.py` (**DersKaydi**), `models/hatalar.py` (**SalonHatasi**, **DogrulamaHatasi**, **IsKuraliHatasi**), `services/salon_yonetimi.py` (**SalonYonetimi**), `veritabani.sql` |
| Arzu Oktay | 20252425258 | arrzuoktayy | Model ve arayüz katmanı: `models/kisi.py` (**Kisi**), `models/uye.py` (**Uye**), `models/antrenor.py` (**Antrenor**), `models/ders.py` (**Ders**), `models/dogrulama.py`, `gui/` klasöründeki tüm ekranlar, `main.py` |

Ortak yapılanlar: sınıf diyagramı, ekran görüntüleri, sunum.

## Projenin amacı

Küçük ve orta ölçekli spor salonları üye kayıtlarını, üyelik sürelerini ve grup derslerini çoğunlukla defter ya da Excel ile takip eder. Bu durumda üyeliği biten birinin derse girmesi, dolu bir derse fazla kişi yazılması veya bir antrenöre aynı saatte iki ders verilmesi kolayca gözden kaçar.

Bu masaüstü uygulaması şunları tek yerde toplar:

- Üyelik paketleri (süre ve ücret) ve bu paketlere göre otomatik hesaplanan üyelik bitiş tarihi
- Üye, antrenör, ders ve ders kaydı işlemleri (ekle, listele, güncelle, sil, ara)
- İş kuralları: üyeliği bitmiş üye derse yazılamaz, dolu derse kayıt yapılamaz, aynı üye aynı derse iki kez yazılamaz, antrenörün aynı gün ve saatte iki dersi olamaz, kullanımdaki paket veya dersi olan antrenör silinemez
- Üye listesinde üyeliği bitmiş kişiler gri, 10 gün içinde bitecek olanlar turuncu gösterilir

## Kullanılan teknolojiler

- **Dil:** Python 3.8 ve üzeri
- **GUI modülü:** Tkinter (`ttk` bileşenleriyle). Python ile birlikte gelir, ayrıca kurulum gerekmez. Windows'ta işletim sisteminin kendi teması (`vista`) kullanılır.
- **Yazı tipi:** Inter (`gui/fontlar/` içinde, SIL Open Font License). Windows'ta program açılırken yalnızca bu uygulama için yüklenir, bilgisayara kurmak gerekmez. Yüklenemezse Segoe UI kullanılır.
- **Veri tabanı:** SQLite (`sqlite3` modülü). `kod/spor_salonu.db` dosyası zip içindedir.
- **Harici kütüphane:** Yok. `requirements.txt` bu yüzden yalnızca açıklama içerir.

## Kurulum ve çalıştırma

1. Zip dosyasını açın.
2. PyCharm'da **File → Open** ile `kod` klasörünü açın.
3. Python yorumlayıcısı seçili değilse **Settings → Project → Python Interpreter** üzerinden Python 3.8 veya üzerini seçin.
4. `main.py` dosyasına sağ tıklayıp **Run 'main'** seçin.

Komut satırından çalıştırmak için `kod` klasöründe: `python main.py`

`spor_salonu.db` dosyası silinirse uygulama ilk açılışta tabloları yeniden oluşturur ve örnek verileri ekler.

## Proje yapısı

```
kod/
├── main.py                  Başlangıç dosyası
├── requirements.txt
├── spor_salonu.db           SQLite veri tabanı
├── models/                  İş mantığı sınıfları (model)
│   ├── kisi.py              Kisi (soyut ebeveyn sınıf)
│   ├── uye.py               Uye(Kisi)
│   ├── antrenor.py          Antrenor(Kisi)
│   ├── paket.py             UyelikPaketi
│   ├── ders.py              Ders
│   ├── ders_kaydi.py        DersKaydi
│   ├── hatalar.py           SalonHatasi, DogrulamaHatasi, IsKuraliHatasi
│   └── dogrulama.py         Ortak doğrulama ve tarih fonksiyonları
├── services/
│   └── salon_yonetimi.py    SalonYonetimi (iş kuralları, arayüz ile veri tabanı arası)
├── database/
│   └── veritabani.py        VeriTabani (bütün SQL işlemleri)
└── gui/                     Arayüz sınıfları
    ├── ana_pencere.py       AnaPencere (menü, sekmeler, durum çubuğu)
    ├── stil.py              Tema, renkler ve Inter font yükleme
    ├── fontlar/             Inter font dosyaları ve lisansı
    ├── temel_sekme.py       TemelSekme (CRUD ekranlarının ortak ebeveyni)
    ├── uye_sekmesi.py       UyeSekmesi
    ├── kayit_sekmesi.py     KayitSekmesi
    ├── ders_sekmesi.py      DersSekmesi
    ├── antrenor_sekmesi.py  AntrenorSekmesi
    └── paket_sekmesi.py     PaketSekmesi
```

Katmanlar arasındaki akış: **gui → services (SalonYonetimi) → database (VeriTabani) → SQLite**. Arayüz dosyalarında SQL ve iş kuralı yoktur; arayüz yalnızca formdaki değerleri `SalonYonetimi` sınıfına gönderir ve dönen hatayı kullanıcıya gösterir.

## Teknik gereksinimlerin karşılanması

| Gereksinim (grup) | Projede |
|---|---|
| En az 5 sınıf (GUI hariç) | 11 sınıf: Kisi, Uye, Antrenor, UyelikPaketi, Ders, DersKaydi, SalonYonetimi, VeriTabani, SalonHatasi, DogrulamaHatasi, IsKuraliHatasi |
| Kalıtım | `Kisi → Uye`, `Kisi → Antrenor` (Kisi soyut sınıf, `rol()` soyut metot); `SalonHatasi → DogrulamaHatasi / IsKuraliHatasi`; arayüzde `TemelSekme → 5 CRUD sekmesi` |
| Kapsülleme | Her sınıfta `__init__`; tüm model alanları `_` ile gizli ve `@property` setter'larında doğrulanıyor; `tam_ad`, `bitis_tarihi`, `aylik_ucret`, `bos_yer` salt okunur property |
| Ayrı veri tabanı sınıfı | `VeriTabani`: bütün SQL burada, tüm sorgular parametreli (`?`) |
| En az 3 tablo, en az 1 FK | 5 tablo, 4 foreign key: `uyeler.paket_id`, `dersler.antrenor_id`, `ders_kayitlari.uye_id`, `ders_kayitlari.ders_id` |
| CRUD arayüzden | Üye, antrenör, paket, ders ve ders kaydı ekranlarının hepsinde Ekle, listele (arama ile), Güncelle, Sil |
| En az 3 pencere/sekme | 5 sekme: Üyeler, Ders Kayıtları, Dersler, Antrenörler, Paketler |
| Hata yönetimi | Model setter'larında doğrulama; `SalonHatasi` türleri uyarı olarak, beklenmeyen hatalar `try/except` ile hata mesajı olarak gösterilir; silme işlemlerinde onay sorulur |

## Teslim dosyaları

| Dosya | İçerik |
|---|---|
| `kod/` | Kaynak kod, `main.py`, `requirements.txt`, `spor_salonu.db` |
| `README.md` | Bu dosya |
| `sinif_diyagrami.png` | UML sınıf diyagramı |
| `ekran_goruntuleri.pdf` | Her ekranın görüntüsü ve açıklaması |
| `veritabani.sql` | CREATE TABLE, örnek INSERT ve temel sorgular |
| `sunum.pdf` | Ders sunumu |
| `commit_gecmisi.pdf` | GitHub Commits ve Contributors sayfaları |

## Yapay Zekâ Kullanım Beyanı

| Katman / dosya | Kullanılan araç | Ne için kullanıldı |
|---|---|---|
| Arayüz (`gui/`) | [araç adı] | [ör. pencere yerleşimi, tema ve arayüz kodu] |
| Veri tabanı şeması ve SQL (`veritabani.sql`, sorgular) | [araç adı] | [ör. tablo tasarımı, SQL sözdizimi, hata çözümü] |
| Dokümantasyon (README, sınıf diyagramı) | [araç adı] | [ör. README düzenleme, diyagram çizimi] |
| Python OOP iş mantığı (`models/`, `services/`, `database/veritabani.py`) | [araç adı / kullanılmadı] | [kullanıldıysa ne için] |

## GitHub deposu

https://github.com/elfwsd35/S3_G04_SporSalonuTakip
