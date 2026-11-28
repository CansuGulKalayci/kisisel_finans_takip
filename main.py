"""Kişisel Finans Takip Uygulaması - terminal menüsü."""
from datetime import datetime
import veri


# ---------- Yardımcı fonksiyonlar (kullanıcıdan güvenli giriş alma) ----------

def para(deger):
    """1234.5 -> '1.234,50 TL'"""
    return f"{deger:,.2f} TL".replace(",", "X").replace(".", ",").replace("X", ".")


def tutar_al():
    while True:
        try:
            tutar = float(input("Tutar (TL): ").replace(",", "."))
            if tutar > 0:
                return tutar
            print("Tutar 0'dan büyük olmalı.")
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")


def tarih_al():
    """Kullanıcı GG.AA.YYYY yazar, boş bırakırsa bugün. Veritabanına YYYY-AA-GG olarak gider."""
    while True:
        giris = input("Tarih (GG.AA.YYYY, boş = bugün): ").strip()
        if giris == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(giris, "%d.%m.%Y").strftime("%Y-%m-%d")
        except ValueError:
            print("Tarih formatı hatalı. Örnek: 25.03.2026")


def tarih_goster(tarih):
    """2026-03-25 -> 25.03.2026"""
    return datetime.strptime(tarih, "%Y-%m-%d").strftime("%d.%m.%Y")


# ---------- Menü işlemleri ----------

def islem_ekle(tur):
    print(f"\n--- Yeni {tur} ---")
    tutar = tutar_al()
    kategori = input("Kategori (örn. Market, Maaş): ").strip().title() or "Diğer"
    aciklama = input("Açıklama (isteğe bağlı): ").strip()
    tarih = tarih_al()
    veri.islem_ekle(tur, tutar, kategori, aciklama, tarih)
    print(f"{tur.capitalize()} kaydedildi.")


def islemleri_listele():
    islemler = veri.islemleri_getir()
    if not islemler:
        print("\nHenüz kayıt yok.")
        return
    print(f"\n{'ID':<4}{'Tarih':<12}{'Tür':<7}{'Kategori':<14}{'Tutar':>16}  Açıklama")
    print("-" * 70)
    for i in islemler:
        isaret = "+" if i["tur"] == "gelir" else "-"
        print(f"{i['id']:<4}{tarih_goster(i['tarih']):<12}{i['tur']:<7}{i['kategori']:<14}"
              f"{isaret + para(i['tutar']):>16}  {i['aciklama']}")


def islem_sil():
    islemleri_listele()
    try:
        islem_id = int(input("\nSilinecek işlemin ID'si: "))
    except ValueError:
        print("Geçersiz ID.")
        return
    if veri.islem_sil(islem_id):
        print("İşlem silindi.")
    else:
        print("Bu ID'ye sahip bir işlem bulunamadı.")


def ozet():
    gelir = veri.toplam("gelir")
    gider = veri.toplam("gider")
    bakiye = gelir - gider
    print("\n--- Özet ---")
    print(f"Toplam gelir : {para(gelir)}")
    print(f"Toplam gider : {para(gider)}")
    print(f"Bakiye       : {para(bakiye)}")
    if bakiye < 0:
        print("Uyarı: Giderleriniz gelirinizi aşıyor!")


def kategori_raporu():
    """Giderlerin kategorilere göre yüzdelik dağılımını çubukla gösterir."""
    dagilim = veri.kategori_toplamlari("gider")
    genel_toplam = sum(tutar for _, tutar in dagilim)
    if genel_toplam == 0:
        print("\nHenüz gider kaydı yok.")
        return
    print("\n--- Gider Dağılımı ---")
    for kategori, tutar in dagilim:
        yuzde = tutar / genel_toplam * 100
        cubuk = "#" * round(yuzde / 5)      # her 5% için bir #
        print(f"{kategori:<14}{para(tutar):>16}  %{yuzde:5.1f}  {cubuk}")


def menu():
    print("\n===== KİŞİSEL FİNANS TAKİP =====")
    print("1) Gelir ekle")
    print("2) Gider ekle")
    print("3) İşlemleri listele")
    print("4) İşlem sil")
    print("5) Özet (gelir / gider / bakiye)")
    print("6) Gider dağılımı (kategoriye göre)")
    print("0) Çıkış")
    return input("Seçiminiz: ").strip()


def main():
    secenekler = {
        "1": lambda: islem_ekle("gelir"),
        "2": lambda: islem_ekle("gider"),
        "3": islemleri_listele,
        "4": islem_sil,
        "5": ozet,
        "6": kategori_raporu,
    }
    while True:
        secim = menu()
        if secim == "0":
            print("Görüşmek üzere!")
            break
        islem = secenekler.get(secim)
        if islem:
            islem()
        else:
            print("Geçersiz seçim, tekrar deneyin.")


if __name__ == "__main__":
    main()
