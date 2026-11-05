"""Görev 1: Otsu yöntemi ile global eşikleme."""

import cv2


def otsu_esikleme(gri, bulaniklastir=True, nesne_koyu=True):
    """
    Otsu yöntemiyle tek bir global eşik değeri bulur ve binary görüntü üretir.

    Parametreler
    ------------
    gri           : gri tonlamalı görüntü (uint8)
    bulaniklastir : True ise önce Gauss bulanıklığı uygulanır (gürültüyü azaltır)
    nesne_koyu    : True  -> koyu nesne / açık arka plan (nesne beyaz çıkar)
                    False -> açık nesne / koyu arka plan

    Dönüş
    -----
    (esik_degeri, binary_goruntu)
    """
    if bulaniklastir:
        gri = cv2.GaussianBlur(gri, (5, 5), 0)

    tur = cv2.THRESH_BINARY_INV if nesne_koyu else cv2.THRESH_BINARY

    esik, binary = cv2.threshold(gri, 0, 255, tur + cv2.THRESH_OTSU)
    return esik, binary