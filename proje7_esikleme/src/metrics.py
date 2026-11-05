"""Görev 3: Segmentasyon sonuçlarını sayısal olarak karşılaştırma."""

import cv2
import numpy as np


def beyaz_oran(binary):
    """Beyaz (nesne) piksellerin yüzdesi."""
    return np.sum(binary == 255) / binary.size * 100


def nesne_sayisi(binary):
    """Bağlantılı bileşen sayısı (arka plan hariç)."""
    sayi, _ = cv2.connectedComponents(binary)
    return sayi - 1


def kucuk_gurultu_sayisi(binary, alan_esigi=20):
    """Alanı alan_esigi'nden küçük bileşenlerin sayısı (gürültü göstergesi)."""
    _, _, stats, _ = cv2.connectedComponentsWithStats(binary)
    alanlar = stats[1:, cv2.CC_STAT_AREA]  # 0. bileşen arka plandır
    return int(np.sum(alanlar < alan_esigi))


def raporla(binary, isim):
    """Metrikleri (sözlük, yazı) olarak döndürür."""
    sonuc = {
        "isim": isim,
        "beyaz_oran": beyaz_oran(binary),
        "nesne_sayisi": nesne_sayisi(binary),
        "gurultu": kucuk_gurultu_sayisi(binary),
    }
    yazi = (f"  [{isim:<8}] Beyaz oran: %{sonuc['beyaz_oran']:5.1f} | "
            f"Nesne: {sonuc['nesne_sayisi']:4d} | "
            f"Gürültü (küçük bileşen): {sonuc['gurultu']:4d}")
    return sonuc, yazi
 