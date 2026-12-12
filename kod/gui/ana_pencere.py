import tkinter as tk
from tkinter import messagebox, ttk

from gui.antrenor_sekmesi import AntrenorSekmesi
from gui.ders_sekmesi import DersSekmesi
from gui.kayit_sekmesi import KayitSekmesi
from gui.paket_sekmesi import PaketSekmesi
import gui.stil as stil
from gui.stil import RENK, UYGULAMA_ADI, inter_fontunu_yukle, stil_uygula
from gui.uye_sekmesi import UyeSekmesi


class AnaPencere(tk.Tk):
    SEKMELER = [("Üyeler", UyeSekmesi), ("Ders Kayıtları", KayitSekmesi),
                ("Dersler", DersSekmesi), ("Antrenörler", AntrenorSekmesi),
                ("Paketler", PaketSekmesi)]

    def __init__(self, yonetim, kapaninca=None):
        inter_fontunu_yukle()
        super().__init__()
        self.yonetim = yonetim
        self._kapaninca = kapaninca
        self.title(f"{UYGULAMA_ADI} - Spor Salonu Takip")
        self.geometry("1200x640")
        self.minsize(950, 520)
        stil_uygula(self)
        self._menu_kur()
        self._ust_serit_kur()
        self._durum_cubugu_kur()
        self._sekmeleri_kur()
        self.protocol("WM_DELETE_WINDOW", self._kapat)

    def _menu_kur(self):
        menu = tk.Menu(self)
        dosya = tk.Menu(menu, tearoff=0)
        dosya.add_command(label="Çıkış", command=self._kapat)
        menu.add_cascade(label="Dosya", menu=dosya)
        yardim = tk.Menu(menu, tearoff=0)
        yardim.add_command(label="Hakkında", command=self._hakkinda)
        menu.add_cascade(label="Yardım", menu=yardim)
        self.config(menu=menu)

    def _ust_serit_kur(self):
        self._serit = tk.Canvas(self, height=46, highlightthickness=0, bd=0)
        self._serit.pack(fill="x")
        self._serit.bind("<Configure>", self._seridi_ciz)

    def _seridi_ciz(self, olay):
        c = self._serit
        c.delete("all")
        bas = [int(RENK["yesil"][i:i + 2], 16) for i in (1, 3, 5)]
        son = [int(RENK["mavi"][i:i + 2], 16) for i in (1, 3, 5)]
        genislik = max(olay.width, 1)
        for x in range(0, genislik, 2):
            oran = x / genislik
            r, g, b = (int(bas[i] + (son[i] - bas[i]) * oran) for i in range(3))
            c.create_line(x, 0, x, 46, width=2, fill=f"#{r:02x}{g:02x}{b:02x}")
        c.create_text(14, 23, anchor="w", text=UYGULAMA_ADI, fill="white",
                      font=(stil.YAZI, 15, "bold"))
        c.create_text(100, 25, anchor="w", text="Spor Salonu Takip", fill="#E3F4EA",
                      font=(stil.YAZI, 10))

    def _durum_cubugu_kur(self):
        self._durum = tk.StringVar(value="Hazır")
        cubuk = ttk.Frame(self, style="Durum.TFrame", padding=(8, 3))
        cubuk.pack(side="bottom", fill="x")
        ttk.Label(cubuk, textvariable=self._durum, style="Durum.TLabel").pack(side="left")

    def _sekmeleri_kur(self):
        self.defter = ttk.Notebook(self)
        self.defter.pack(fill="both", expand=True, padx=8, pady=8)
        for baslik, sinif in self.SEKMELER:
            self.defter.add(sinif(self.defter, self.yonetim), text=baslik)
        self.defter.bind("<<NotebookTabChanged>>", self._sekme_degisti)

    def durum_yaz(self, metin):
        self._durum.set(metin)

    def _sekme_degisti(self, _olay):
        sekme = self.nametowidget(self.defter.select())
        sekme.yenile()

    def _hakkinda(self):
        messagebox.showinfo(
            "Hakkında",
            f"{UYGULAMA_ADI} - Spor Salonu Takip\n\n"
            "MBP 207 Görsel Programlama Dönem Sonu Projesi\n"
            "Section 3 - Grup 04\n\n"
            "Elif Karataş\nArzu Oktay",
            parent=self)

    def _kapat(self):
        if self._kapaninca:
            self._kapaninca()
        self.destroy()
