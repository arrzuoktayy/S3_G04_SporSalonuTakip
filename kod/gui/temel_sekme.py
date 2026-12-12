import tkinter as tk
from tkinter import messagebox, ttk

from gui.stil import RENK
from models.hatalar import SalonHatasi


class TemelSekme(ttk.Frame):
    BASLIK = ""
    KOLONLAR = []

    def __init__(self, ust, yonetim):
        super().__init__(ust, padding=16)
        self.yonetim = yonetim
        self.alanlar = {}
        self._varsayilanlar = {}
        self._kayitlar = {}
        self._satir = 0
        self.secili_id = None
        self._arayuzu_kur()
        self.yenile()

    def _arayuzu_kur(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        form_cerceve = ttk.LabelFrame(self, text=f"{self.BASLIK} Bilgileri",
                                      style="Grup.TLabelframe", padding=12)
        form_cerceve.grid(row=0, column=0, sticky="nsw", padx=(0, 10))

        self.form = ttk.Frame(form_cerceve, style="Grup.TFrame")
        self.form.grid(row=0, column=0, sticky="new")
        self.form.columnconfigure(1, weight=1)
        self.form_olustur()

        butonlar = ttk.Frame(form_cerceve, style="Grup.TFrame")
        butonlar.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        for i, (metin, stil, komut) in enumerate([
                ("Ekle", "Vurgu.TButton", self._ekle_tikla),
                ("Güncelle", "Mavi.TButton", self._guncelle_tikla),
                ("Sil", "Sil.TButton", self._sil_tikla),
                ("Temizle", "TButton", self.formu_temizle)]):
            ttk.Button(butonlar, text=metin, style=stil, width=9,
                       command=komut).grid(row=0, column=i, padx=(0 if i == 0 else 4, 0))

        liste_cerceve = ttk.LabelFrame(self, text=f"{self.BASLIK} Listesi",
                                       style="Grup.TLabelframe", padding=12)
        liste_cerceve.grid(row=0, column=1, sticky="nsew")
        liste_cerceve.columnconfigure(0, weight=1)
        liste_cerceve.rowconfigure(1, weight=1)

        ust = ttk.Frame(liste_cerceve, style="Grup.TFrame")
        ust.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
        ttk.Label(ust, text="Ara:").grid(row=0, column=0, padx=(0, 6))
        self.arama = tk.StringVar()
        ttk.Entry(ust, textvariable=self.arama, width=30).grid(row=0, column=1)
        self.arama.trace_add("write", lambda *_: self.yenile())

        self.tablo = ttk.Treeview(liste_cerceve, columns=[k[0] for k in self.KOLONLAR],
                                  show="headings", selectmode="browse")
        for anahtar, baslik, genislik in self.KOLONLAR:
            self.tablo.heading(anahtar, text=baslik, anchor="w")
            self.tablo.column(anahtar, width=genislik, minwidth=40, anchor="w")
        self.tablo.tag_configure("pasif", foreground=RENK["pasif_satir"])
        self.tablo.tag_configure("uyari", foreground=RENK["uyari"])
        self.tablo.tag_configure("serit", background=RENK["seritli_satir"])
        self.tablo.grid(row=1, column=0, sticky="nsew")
        kaydirma = ttk.Scrollbar(liste_cerceve, orient="vertical", command=self.tablo.yview)
        kaydirma.grid(row=1, column=1, sticky="ns")
        self.tablo.configure(yscrollcommand=kaydirma.set)
        self.tablo.bind("<<TreeviewSelect>>", self._secim_degisti)

    def durum_yaz(self, metin):
        ust_pencere = self.winfo_toplevel()
        if hasattr(ust_pencere, "durum_yaz"):
            ust_pencere.durum_yaz(metin)

    def _etiket(self, metin):
        ttk.Label(self.form, text=f"{metin}:").grid(row=self._satir, column=0, sticky="w",
                                                    padx=(0, 10), pady=4)

    def giris_ekle(self, anahtar, etiket, varsayilan=""):
        self._etiket(etiket)
        kutu = ttk.Entry(self.form, width=24)
        kutu.grid(row=self._satir, column=1, sticky="ew", pady=4)
        self._satir += 1
        self.alanlar[anahtar] = kutu
        self._varsayilanlar[anahtar] = varsayilan
        self.deger_yaz(anahtar, varsayilan)

    def secim_ekle(self, anahtar, etiket, degerler=()):
        self._etiket(etiket)
        kutu = ttk.Combobox(self.form, values=list(degerler), state="readonly", width=22)
        kutu.grid(row=self._satir, column=1, sticky="ew", pady=4)
        self._satir += 1
        self.alanlar[anahtar] = kutu
        self._varsayilanlar[anahtar] = ""

    def deger(self, anahtar):
        return self.alanlar[anahtar].get().strip()

    def deger_yaz(self, anahtar, deger):
        kutu = self.alanlar[anahtar]
        if isinstance(kutu, ttk.Combobox):
            kutu.set(deger)
        else:
            kutu.delete(0, tk.END)
            kutu.insert(0, str(deger))

    def secenek_ayarla(self, anahtar, degerler):
        self.alanlar[anahtar]["values"] = list(degerler)

    @staticmethod
    def secenegi_bul(secenekler, kayit_id):
        for secenek in secenekler:
            if secenek.startswith(f"{kayit_id} - "):
                return secenek
        return ""

    def yenile(self):
        self.secenekleri_yenile()
        self.tablo.delete(*self.tablo.get_children())
        self._kayitlar.clear()
        for sira, nesne in enumerate(self.kayitlari_getir(self.arama.get().strip())):
            self._kayitlar[nesne.id] = nesne
            etiketler = tuple(self.satir_etiketi(nesne))
            if sira % 2:
                etiketler += ("serit",)
            self.tablo.insert("", "end", iid=str(nesne.id),
                              values=self.satir_degerleri(nesne), tags=etiketler)
        self.durum_yaz(f"{self.BASLIK}: {len(self._kayitlar)} kayıt listeleniyor.")

    def formu_temizle(self):
        for anahtar in self.alanlar:
            self.deger_yaz(anahtar, self._varsayilanlar.get(anahtar, ""))
        self.secili_id = None
        if self.tablo.selection():
            self.tablo.selection_remove(self.tablo.selection())

    def _secim_degisti(self, _olay=None):
        secim = self.tablo.selection()
        if not secim:
            return
        self.secili_id = int(secim[0])
        self.formu_doldur(self._kayitlar[self.secili_id])

    def _islem_yap(self, islem, basari_mesaji):
        try:
            islem()
        except SalonHatasi as hata:
            messagebox.showwarning("Kontrol edin", str(hata), parent=self)
            return
        except Exception as hata:
            messagebox.showerror("Hata", f"Beklenmeyen bir hata oluştu:\n{hata}", parent=self)
            return
        self.formu_temizle()
        self.yenile()
        self.durum_yaz(basari_mesaji)

    def _ekle_tikla(self):
        if self.secili_id is not None:
            if not messagebox.askyesno(
                    "Yeni kayıt",
                    "Listeden bir kayıt seçili. Formdaki bilgilerle YENİ bir kayıt "
                    "eklensin mi?\n(Seçili kaydı değiştirmek için Güncelle'yi kullanın.)",
                    parent=self):
                return
        self._islem_yap(self.ekle, f"{self.BASLIK} eklendi.")

    def _guncelle_tikla(self):
        if self.secili_id is None:
            messagebox.showinfo("Seçim yok", "Önce listeden bir kayıt seçin.", parent=self)
            return
        secili = self.secili_id
        self._islem_yap(lambda: self.guncelle(secili), f"{self.BASLIK} güncellendi.")

    def _sil_tikla(self):
        if self.secili_id is None:
            messagebox.showinfo("Seçim yok", "Önce listeden bir kayıt seçin.", parent=self)
            return
        secili = self.secili_id
        if not messagebox.askyesno("Silme onayı", self.silme_sorusu(self._kayitlar[secili]),
                                   parent=self):
            return
        self._islem_yap(lambda: self.sil(secili), f"{self.BASLIK} silindi.")

    def form_olustur(self):
        raise NotImplementedError

    def kayitlari_getir(self, arama):
        raise NotImplementedError

    def satir_degerleri(self, nesne):
        raise NotImplementedError

    def formu_doldur(self, nesne):
        raise NotImplementedError

    def ekle(self):
        raise NotImplementedError

    def guncelle(self, kayit_id):
        raise NotImplementedError

    def sil(self, kayit_id):
        raise NotImplementedError

    def secenekleri_yenile(self):
        pass

    def satir_etiketi(self, nesne):
        return ()

    def silme_sorusu(self, nesne):
        return "Seçili kayıt silinsin mi?"
