"""Yardımcı fonksiyonlar: okuma, kaydetme, etiketleme, birleştirme."""

import os

import cv2
import numpy as np


def klasor_olustur(*yollar):
    """Verilen klasörleri yoksa oluşturur."""
    for yol in yollar:
        os.makedirs(yol, exist_ok=True)


def gri_oku(yol):
    """Görüntüyü gri tonlamalı okur. Dosya yoksa hata verir."""
    img = cv2.imread(yol, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Görüntü bulunamadı: {yol}")
    return img


def etiketle(img, yazi):
    """Görüntünün sol üstüne başlık yazar (3 kanallı çıktı döndürür)."""
    if img.ndim == 2:
        out = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    else:
        out = img.copy()

    cv2.putText(out, yazi, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 0, 255), 2, cv2.LINE_AA)
    return out


def yan_yana_birlestir(*goruntuler):
    """Aynı boyuttaki görüntüleri yatay olarak birleştirir."""
    return np.hstack(goruntuler)


def kaydet(yol, img):
    """Görüntüyü diske kaydeder."""
    basarili = cv2.imwrite(yol, img)
    if not basarili:
        raise IOError(f"Kaydedilemedi: {yol}")