"""Servis Modeli Karar Aracı (BGP 215 - Ö1 projesi).

IaaS, PaaS, SaaS, FaaS ve DaaS için "kim neyi yönetir" matrisini okur,
müşterinin yönettiği katman sayısını hesaplar ve grafiğini çizer.
Sonuçlar outputs/ klasörüne dosya olarak kaydedilir.

Çalıştırma:  python servis_modeli_karar_araci.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Dosya yolları: bu .py dosyasının bulunduğu klasöre göre (göreli) belirlenir.
KOK = Path(__file__).resolve().parent
MATRIS_YOLU = KOK / "data" / "sorumluluk_matrisi.csv"
CIKTI_KLASORU = KOK / "outputs"


def matrisi_oku(yol):
    """CSV dosyasını okuyup DataFrame olarak döndürür."""
    # utf-8-sig: dosya Excel'den BOM'lu kaydedilse de Türkçe karakterler bozulmaz
    return pd.read_csv(yol, encoding="utf-8-sig")


def katman_say(matris):
    """Her servis modelinde müşterinin ve sağlayıcının kaç katman yönettiğini sayar."""
    modeller = matris.columns[1:]  # ilk sütun 'katman' adıdır, geri kalanı modellerdir
    satirlar = []
    for model in modeller:
        musteri = int((matris[model] == "Müşteri").sum())  # 'Müşteri' yazan hücreleri say
        satirlar.append({
            "model": model,
            "musteri_katman_sayisi": musteri,
            "saglayici_katman_sayisi": len(matris) - musteri,
        })
    return pd.DataFrame(satirlar)


def grafik_ciz(sayilar, dosya):
    """Müşteri katman sayılarını çubuk grafik olarak PNG dosyasına kaydeder."""
    toplam_katman = sayilar.loc[0, "musteri_katman_sayisi"] + sayilar.loc[0, "saglayici_katman_sayisi"]
    plt.figure(figsize=(7, 4.5))
    cubuklar = plt.bar(sayilar["model"], sayilar["musteri_katman_sayisi"], color="#2a7f9e")
    plt.bar_label(cubuklar)  # her çubuğun üstüne sayıyı yaz
    plt.title("Servis modellerinde müşterinin yönettiği katman sayısı")
    plt.xlabel("Servis modeli")
    plt.ylabel(f"Müşterinin yönettiği katman (toplam {toplam_katman})")
    plt.yticks(range(toplam_katman + 1))
    plt.tight_layout()
    plt.savefig(dosya, dpi=150)  # önce kaydet
    plt.close()


def main():
    CIKTI_KLASORU.mkdir(exist_ok=True)

    matris = matrisi_oku(MATRIS_YOLU)
    sayilar = katman_say(matris)
    sayilar.to_csv(CIKTI_KLASORU / "katman_sayilari.csv", index=False, encoding="utf-8-sig")
    grafik_ciz(sayilar, CIKTI_KLASORU / "katman_grafigi.png")

    print(sayilar.to_string(index=False))
    print("Çıktılar 'outputs/' klasörüne kaydedildi.")


if __name__ == "__main__":
    main()
