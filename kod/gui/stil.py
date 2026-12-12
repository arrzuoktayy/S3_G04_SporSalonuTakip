import ctypes
import os
import sys
from tkinter import font as tkfont
from tkinter import ttk

UYGULAMA_ADI = "RawFit"

RENK = {
    "arka_plan": "#EEF5F8",
    "panel": "#FFFFFF",
    "mavi": "#1F6FB2",
    "mavi_koyu": "#175A93",
    "mavi_acik": "#D6E8F7",
    "yesil": "#2E9E62",
    "yesil_koyu": "#237D4D",
    "yesil_acik": "#D3F0DF",
    "seritli_satir": "#F3F8FC",
    "cizgi": "#B7CFDF",
    "metin": "#1E2A30",
    "soluk_metin": "#5B6B72",
    "pasif_satir": "#9AA4AE",
    "uyari": "#B54708",
    "tehlike": "#C0392B",
    "tehlike_koyu": "#A93226",
}

YAZI = "Inter"
YEDEK_YAZI = "Segoe UI"
FONT_KLASORU = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontlar")


def inter_fontunu_yukle():
    if not sys.platform.startswith("win") or not os.path.isdir(FONT_KLASORU):
        return
    for dosya in os.listdir(FONT_KLASORU):
        if dosya.lower().endswith(".ttf"):
            yol = os.path.join(FONT_KLASORU, dosya)
            ctypes.windll.gdi32.AddFontResourceExW(yol, 0x10, 0)  # 0x10: font sadece bu programa yüklenir


def stil_uygula(pencere):
    global YAZI
    if YAZI not in tkfont.families(pencere):
        YAZI = YEDEK_YAZI

    for ad in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        tkfont.nametofont(ad).configure(family=YAZI, size=10)
    pencere.configure(bg=RENK["arka_plan"])

    stil = ttk.Style(pencere)
    stil.theme_use("clam")

    stil.configure(".", background=RENK["arka_plan"], foreground=RENK["metin"],
                   bordercolor=RENK["cizgi"], focuscolor=RENK["mavi"])
    stil.configure("TLabel", background=RENK["arka_plan"])

    stil.configure("TNotebook", background=RENK["arka_plan"], bordercolor=RENK["cizgi"],
                   tabmargins=(2, 6, 2, 0))
    stil.configure("TNotebook.Tab", padding=(14, 6), background=RENK["mavi_acik"],
                   foreground=RENK["mavi_koyu"], bordercolor=RENK["cizgi"])
    stil.map("TNotebook.Tab",
             background=[("selected", RENK["mavi"]), ("active", "#C3DCF1")],
             foreground=[("selected", "white")],
             font=[("selected", (YAZI, 10, "bold"))])

    stil.configure("Grup.TLabelframe", background=RENK["arka_plan"],
                   bordercolor=RENK["cizgi"], relief="groove")
    stil.configure("Grup.TLabelframe.Label", background=RENK["arka_plan"],
                   foreground=RENK["mavi_koyu"], font=(YAZI, 10, "bold"))
    stil.configure("Grup.TFrame", background=RENK["arka_plan"])

    stil.configure("TEntry", fieldbackground="white", padding=3)
    stil.map("TEntry", bordercolor=[("focus", RENK["yesil"])],
             lightcolor=[("focus", RENK["yesil"])])
    stil.configure("TCombobox", fieldbackground="white", padding=2,
                   arrowcolor=RENK["mavi"])
    stil.map("TCombobox", fieldbackground=[("readonly", "white")],
             bordercolor=[("focus", RENK["yesil"])])

    stil.configure("TButton", padding=(8, 5), background="#F5F9FC")
    stil.map("TButton", background=[("active", RENK["mavi_acik"])])
    stil.configure("Vurgu.TButton", background=RENK["yesil"], foreground="white",
                   bordercolor=RENK["yesil_koyu"], font=(YAZI, 10, "bold"))
    stil.map("Vurgu.TButton", background=[("active", RENK["yesil_koyu"])])
    stil.configure("Mavi.TButton", background=RENK["mavi"], foreground="white",
                   bordercolor=RENK["mavi_koyu"])
    stil.map("Mavi.TButton", background=[("active", RENK["mavi_koyu"])])
    stil.configure("Sil.TButton", background=RENK["tehlike"], foreground="white",
                   bordercolor=RENK["tehlike_koyu"])
    stil.map("Sil.TButton", background=[("active", RENK["tehlike_koyu"])])

    stil.configure("Treeview", rowheight=26, background=RENK["panel"],
                   fieldbackground=RENK["panel"], bordercolor=RENK["cizgi"])
    stil.configure("Treeview.Heading", background=RENK["mavi"], foreground="white",
                   font=(YAZI, 10, "bold"), bordercolor=RENK["mavi_koyu"], padding=(4, 4))
    stil.map("Treeview.Heading", background=[("active", RENK["mavi_koyu"])])
    stil.map("Treeview", background=[("selected", RENK["yesil_acik"])],
             foreground=[("selected", "black")])
    stil.configure("Vertical.TScrollbar", background=RENK["mavi_acik"],
                   troughcolor=RENK["arka_plan"], arrowcolor=RENK["mavi"])

    stil.configure("Durum.TFrame", background=RENK["yesil_acik"])
    stil.configure("Durum.TLabel", background=RENK["yesil_acik"],
                   foreground=RENK["yesil_koyu"])
    return stil
