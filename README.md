# Kişisel Finans Takip (Python)

Gelir ve giderleri kaydeden, bakiye hesaplayan ve harcamaları kategoriye göre raporlayan terminal uygulaması.

## Özellikler
- Gelir / gider ekleme, listeleme, silme
- Toplam gelir, gider ve bakiye özeti
- Gider dağılımı (kategoriye göre yüzde ve çubuk grafik)
- Hatalı girişlere karşı doğrulama (geçersiz tutar, tarih vb.)
- Veriler JSON dosyasında (`veriler.json`) kalıcı olarak saklanır

## Çalıştırma
Python 3 yüklü olmalı. Ek kütüphane gerekmez.

```
python main.py
```

## Dosyalar
- `main.py` : menü ve kullanıcı etkileşimi
- `veri.py` : dosyaya kaydetme / okuma, toplama ve gruplama işlemleri

## Teknolojiler
Python 3, JSON, datetime

## Ekran Görüntüleri
![Özet](cıktı.png)
