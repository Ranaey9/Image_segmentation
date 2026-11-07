# Proje 7: Eşikleme ile Görüntü Segmentasyonu

Otsu (global) ve adaptif (yerel) eşikleme yöntemlerinin karşılaştırılması.

## Kurulum

```
pip3 install -r requirements.txt
```

## Çalıştırma

Proje klasörünün içinden:

```
python3 main.py
```

## Yapı

- `src/otsu.py`     : Otsu global eşikleme (Görev 1)
- `src/adaptive.py` : Adaptif eşikleme (Görev 2)
- `src/metrics.py`  : Karşılaştırma metrikleri (Görev 3)
- `src/utils.py`    : Yardımcı fonksiyonlar
- `images/`         : Giriş görüntüleri (duzgun / duzensiz)
- `results/`        : Çıktılar (otsu, adaptive, comparison, metrics.txt)