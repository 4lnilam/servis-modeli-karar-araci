"""Servis Modeli Karar Aracı (BGP 215 - Ö1 projesi).

IaaS, PaaS, SaaS, FaaS ve DaaS için "kim neyi yönetir" matrisini okur,
müşterinin yönettiği katman sayısını hesaplar ve grafiğini çizer.
Sonuçlar outputs/ klasörüne dosya olarak kaydedilir.

Çalıştırma:  python servis_modeli_karar_araci.py
"""
import sys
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


def modeli_oner(sanal_masaustu, hazir_uygulama_yeterli, sunucu_yonetmek_ister, olay_tetiklemeli):
    """Evet/Hayır (True/False) cevaplarına göre uygun servis modelini döndürür.

    Sıra önemlidir: ilk uyan koşul kazanır (karar ağacı).
    """
    if sanal_masaustu:
        return "DaaS"  # çalışanlara sanal masaüstü gerekiyor
    if hazir_uygulama_yeterli:
        return "SaaS"  # hazır uygulama yetiyorsa kod ve sunucu işi yok
    if sunucu_yonetmek_ister:
        return "IaaS"  # işletim sistemini kendisi yönetmek istiyor
    if olay_tetiklemeli:
        return "FaaS"  # kısa, olay tetiklemeli işler: sunucusuz fonksiyon
    return "PaaS"  # kendi kodu var ama sunucuyla uğraşmak istemiyor


def evet_mi(metin):
    """'Evet' / 'e' yazılırsa True, diğer her şey için False döndürür."""
    return str(metin).strip().lower() in ("evet", "e")


def interaktif_mod(sayilar):
    """Kullanıcıya 4 soru sorar, önerilen modeli ve müşteri katman sayısını yazdırır."""
    print("Soruları Evet (e) veya Hayır (h) ile cevaplayın.")
    sanal = evet_mi(input("Çalışanlara sanal masaüstü gerekli mi? "))
    hazir = evet_mi(input("Hazır bir uygulama yeterli mi? "))
    sunucu = evet_mi(input("Sunucu / işletim sistemini kendiniz yönetmek ister misiniz? "))
    olay = evet_mi(input("İşleriniz kısa ve olay tetiklemeli mi? "))
    model = modeli_oner(sanal, hazir, sunucu, olay)
    katman = sayilar.set_index("model").loc[model, "musteri_katman_sayisi"]
    print(f"Önerilen model: {model} (müşteri {katman} katman yönetir)")


def md_tablo(tablo):
    """DataFrame'i Markdown tablosu metnine çevirir."""
    baslik = "| " + " | ".join(tablo.columns) + " |"
    ayirac = "|" + "---|" * len(tablo.columns)
    satirlar = ["| " + " | ".join(str(d) for d in satir) + " |" for satir in tablo.values]
    return "\n".join([baslik, ayirac] + satirlar)


def senaryolari_test_et(yol, sayilar):
    """Her senaryo için modeli önerir, beklenenle karşılaştırır ve sonuç tablosunu döndürür."""
    senaryolar = pd.read_csv(yol, encoding="utf-8-sig")
    katman_sozlugu = sayilar.set_index("model")["musteri_katman_sayisi"]
    onerilenler = []
    for _, satir in senaryolar.iterrows():  # senaryoları tek tek gez
        onerilenler.append(modeli_oner(
            evet_mi(satir["sanal_masaustu"]),
            evet_mi(satir["hazir_uygulama_yeterli"]),
            evet_mi(satir["sunucu_yonetmek_ister"]),
            evet_mi(satir["olay_tetiklemeli"]),
        ))
    senaryolar["onerilen_model"] = onerilenler
    senaryolar["dogru_mu"] = senaryolar["onerilen_model"] == senaryolar["beklenen_model"]
    senaryolar["musteri_katman_sayisi"] = senaryolar["onerilen_model"].map(katman_sozlugu)
    return senaryolar


def main():
    CIKTI_KLASORU.mkdir(exist_ok=True)

    matris = matrisi_oku(MATRIS_YOLU)
    sayilar = katman_say(matris)
    sayilar.to_csv(CIKTI_KLASORU / "katman_sayilari.csv", index=False, encoding="utf-8-sig")
    grafik_ciz(sayilar, CIKTI_KLASORU / "katman_grafigi.png")

    sonuc = senaryolari_test_et(KOK / "data" / "senaryolar.csv", sayilar)
    sonuc.to_csv(CIKTI_KLASORU / "senaryo_sonuclari.csv", index=False, encoding="utf-8-sig")
    ozet = sonuc[["senaryo_id", "senaryo_adi", "beklenen_model", "onerilen_model",
                  "dogru_mu", "musteri_katman_sayisi"]]
    (CIKTI_KLASORU / "senaryo_sonuclari.md").write_text(
        "# Senaryo sonuçları\n\n" + md_tablo(ozet) + "\n", encoding="utf-8")

    print(sayilar.to_string(index=False))
    print(ozet.to_string(index=False))
    print(f"{int(sonuc['dogru_mu'].sum())}/{len(sonuc)} senaryo beklenenle uyuştu.")
    print("Çıktılar 'outputs/' klasörüne kaydedildi.")

    if "--interaktif" in sys.argv:  # python servis_modeli_karar_araci.py --interaktif
        interaktif_mod(sayilar)


if __name__ == "__main__":
    main()
