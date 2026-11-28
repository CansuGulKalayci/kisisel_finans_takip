"""Verileri dosyaya kaydetme ve dosyadan okuma. Menü ve ekran işleri main.py'de.

Veriler 'veriler.json' dosyasında şu şekilde saklanır (her işlem bir sözlük):
{"id": 1, "tur": "gelir", "tutar": 15000.0, "kategori": "Maaş", "aciklama": "...", "tarih": "2026-03-01"}
"""
import json
import os

# Dosya her zaman bu .py dosyasının yanında durur (hangi klasörden çalıştırırsan çalıştır)
DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "veriler.json")


def yukle():
    """Dosyadaki tüm işlemleri liste olarak döndürür. Dosya yoksa boş liste."""
    if not os.path.exists(DOSYA):
        return []
    with open(DOSYA, "r", encoding="utf-8") as f:
        return json.load(f)


def kaydet(islemler):
    """İşlem listesinin tamamını dosyaya yazar."""
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(islemler, f, ensure_ascii=False, indent=2)


def islem_ekle(tur, tutar, kategori, aciklama, tarih):
    islemler = yukle()
    yeni_id = max((i["id"] for i in islemler), default=0) + 1   # en büyük id + 1
    islemler.append({
        "id": yeni_id, "tur": tur, "tutar": tutar,
        "kategori": kategori, "aciklama": aciklama, "tarih": tarih,
    })
    kaydet(islemler)


def islemleri_getir():
    """Tüm işlemleri yeniden eskiye doğru sıralı döndürür."""
    return sorted(yukle(), key=lambda i: (i["tarih"], i["id"]), reverse=True)


def islem_sil(islem_id):
    """Silindiyse True, böyle bir id yoksa False döndürür."""
    islemler = yukle()
    kalanlar = [i for i in islemler if i["id"] != islem_id]
    if len(kalanlar) == len(islemler):
        return False
    kaydet(kalanlar)
    return True


def toplam(tur):
    """Bir türün (gelir/gider) toplam tutarı."""
    return sum(i["tutar"] for i in yukle() if i["tur"] == tur)


def kategori_toplamlari(tur):
    """[(kategori, toplam), ...] şeklinde, en büyükten küçüğe sıralı."""
    toplamlar = {}
    for i in yukle():
        if i["tur"] == tur:
            toplamlar[i["kategori"]] = toplamlar.get(i["kategori"], 0) + i["tutar"]
    return sorted(toplamlar.items(), key=lambda x: x[1], reverse=True)
