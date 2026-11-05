"""
Proje 7: Eşikleme ile Görüntü Segmentasyonu
Otsu (global) ve adaptif (yerel) eşikleme yöntemlerinin karşılaştırılması.

"""

import os

from src.utils import (klasor_olustur, gri_oku, etiketle,
                       yan_yana_birlestir, kaydet)
from src.otsu import otsu_esikleme
from src.adaptive import adaptif_esikleme
from src.metrics import raporla

# ------------------------- AYARLAR -------------------------
GIRIS_KLASORLERI = {
    "duzgun": "images/duzgun",
    "duzensiz": "images/duzensiz",
}
CIKTI = "results"
UZANTILAR = (".jpg", ".jpeg", ".png", ".bmp")

NESNE_KOYU = True     # Koyu nesne / açık arka plan ise True, tersi ise False
BLOK_BOYUTU = 31      # Adaptif eşikleme penceresi (tek sayı)
C_DEGERI = 10         # Adaptif eşikleme sabiti
# -----------------------------------------------------------


def tek_goruntu_isle(yol, kategori, metin_dosyasi):
    """Bir görüntüye Otsu ve adaptif eşikleme uygular, sonuçları kaydeder."""
    ad = os.path.splitext(os.path.basename(yol))[0]
    gri = gri_oku(yol)

    # Görev 1: Otsu
    esik, otsu = otsu_esikleme(gri, nesne_koyu=NESNE_KOYU)

    # Görev 2: Adaptif
    adaptif = adaptif_esikleme(gri, "gaussian",
                               blok_boyutu=BLOK_BOYUTU, C=C_DEGERI,
                               nesne_koyu=NESNE_KOYU)

    # Çıktıları kaydet
    kaydet(f"{CIKTI}/otsu/{ad}_otsu.png", otsu)
    kaydet(f"{CIKTI}/adaptive/{ad}_adaptif.png", adaptif)

    birlesik = yan_yana_birlestir(
        etiketle(gri, f"Orijinal ({kategori})"),
        etiketle(otsu, f"Otsu (T={esik:.0f})"),
        etiketle(adaptif, f"Adaptif (b={BLOK_BOYUTU}, C={C_DEGERI})"),
    )
    kaydet(f"{CIKTI}/comparison/{ad}_karsilastirma.png", birlesik)

    # Görev 3: Metrikler
    baslik = f"\n=== {ad} ({kategori}) | Otsu eşiği: {esik:.0f} ==="
    _, yazi_otsu = raporla(otsu, "Otsu")
    _, yazi_adaptif = raporla(adaptif, "Adaptif")

    for satir in (baslik, yazi_otsu, yazi_adaptif):
        print(satir)
        metin_dosyasi.write(satir + "\n")


def main():
    klasor_olustur(f"{CIKTI}/otsu", f"{CIKTI}/adaptive", f"{CIKTI}/comparison")

    with open(f"{CIKTI}/metrics.txt", "w", encoding="utf-8") as f:
        for kategori, klasor in GIRIS_KLASORLERI.items():
            if not os.path.isdir(klasor):
                print(f"Klasör yok: {klasor}")
                continue

            for dosya in sorted(os.listdir(klasor)):
                if dosya.lower().endswith(UZANTILAR):
                    tek_goruntu_isle(os.path.join(klasor, dosya), kategori, f)

    print("\nBitti. Sonuçlar 'results/' klasöründe.")


if __name__ == "__main__":
    main()