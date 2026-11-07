"""Görev 2: Adaptif (yerel) eşikleme."""

import cv2


def adaptif_esikleme(gri, yontem="gaussian", blok_boyutu=31, C=10,
                     bulaniklastir=True, nesne_koyu=True):
    """
    Her pikselin eşiğini kendi komşuluğuna göre hesaplar.

    Parametreler
    ------------
    gri         : gri tonlamalı görüntü (uint8)
    yontem      : 'gaussian' (ağırlıklı ortalama) veya 'mean' (düz ortalama)
    blok_boyutu : komşuluk penceresi, TEK ve >= 3 olmalı (ör. 11, 31, 51)
    C           : hesaplanan ortalamadan çıkarılan sabit
    nesne_koyu  : True  -> koyu nesne / açık arka plan (nesne beyaz çıkar)
                  False -> açık nesne / koyu arka plan
    """
    if blok_boyutu % 2 == 0 or blok_boyutu < 3:
        raise ValueError("blok_boyutu tek sayı ve en az 3 olmalıdır.")

    if bulaniklastir:
        gri = cv2.GaussianBlur(gri, (5, 5), 0)

    if yontem == "gaussian":
        y = cv2.ADAPTIVE_THRESH_GAUSSIAN_C
    elif yontem == "mean":
        y = cv2.ADAPTIVE_THRESH_MEAN_C
    else:
        raise ValueError("yontem 'gaussian' veya 'mean' olmalıdır.")

    tur = cv2.THRESH_BINARY_INV if nesne_koyu else cv2.THRESH_BINARY

    return cv2.adaptiveThreshold(gri, 255, y, tur, blok_boyutu, C)