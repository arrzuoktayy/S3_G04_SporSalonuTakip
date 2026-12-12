import os

from database.veritabani import VeriTabani
from gui.ana_pencere import AnaPencere
from services.salon_yonetimi import SalonYonetimi

VERITABANI_YOLU = os.path.join(os.path.dirname(os.path.abspath(__file__)), "spor_salonu.db")


def main():
    veritabani = VeriTabani(VERITABANI_YOLU)
    yonetim = SalonYonetimi(veritabani)
    pencere = AnaPencere(yonetim, kapaninca=veritabani.kapat)
    pencere.mainloop()


if __name__ == "__main__":
    main()
