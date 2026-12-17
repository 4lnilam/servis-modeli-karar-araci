"""docs/akis_semasi.png dosyasını matplotlib ile çizer (kutu ve oklardan oluşan akış şeması).

Çalıştırma:  python docs/akis_semasi_ciz.py
"""
from pathlib import Path

import matplotlib.pyplot as plt

CIKTI = Path(__file__).resolve().parent / "akis_semasi.png"

fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 16)
ax.set_ylim(0, 10)
ax.axis("off")


def kutu(x, y, metin, renk="#d9edf2", genislik=4.6, yukseklik=0.8):
    """(x, y) merkezli yuvarlak köşeli kutu çizer."""
    ax.add_patch(plt.Rectangle((x - genislik / 2, y - yukseklik / 2), genislik, yukseklik,
                               facecolor=renk, edgecolor="#2a7f9e", linewidth=1.2))
    ax.text(x, y, metin, ha="center", va="center", fontsize=9)


def ok(x1, y1, x2, y2, stil="-"):
    """(x1, y1) noktasından (x2, y2) noktasına ok çizer."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color="#444444", linestyle=stil))


ax.text(3.5, 9.7, "Program akışı", ha="center", fontsize=12, weight="bold")
adimlar = [
    (9.0, "Başla", "#eeeeee"),
    (7.9, "matrisi_oku()\ndata/sorumluluk_matrisi.csv", "#d9edf2"),
    (6.7, "katman_say()\nher modelde 'Müşteri' sayısı", "#d9edf2"),
    (5.5, "grafik_ciz()\noutputs/katman_grafigi.png", "#d9edf2"),
    (4.3, "senaryolari_test_et()\ndata/senaryolar.csv", "#d9edf2"),
    (3.1, "Sonuçları dosyaya yaz\noutputs/*.csv  *.md", "#d9edf2"),
    (2.0, "Bitir", "#eeeeee"),
]
for y, metin, renk in adimlar:
    kutu(3.5, y, metin, renk, yukseklik=0.85 if "\n" in metin else 0.6)
for (y1, _, _), (y2, _, _) in zip(adimlar, adimlar[1:]):
    ok(3.5, y1 - 0.45, 3.5, y2 + 0.45)

ax.text(12, 9.7, "modeli_oner() karar ağacı", ha="center", fontsize=12, weight="bold")
sorular = [
    (8.8, "Sanal masaüstü gerekli mi?", "DaaS"),
    (7.4, "Hazır uygulama yeterli mi?", "SaaS"),
    (6.0, "Sunucu/işletim sistemini\nkendim yönetmek isterim", "IaaS"),
    (4.6, "Olay tetiklemeli\nkısa işler mi?", "FaaS"),
]
for y, soru, cevap in sorular:
    kutu(11, y, soru, "#fdf0d5", genislik=3.6, yukseklik=0.85)
    ok(12.8, y, 13.9, y)
    ax.text(13.35, y + 0.15, "Evet", ha="center", fontsize=8)
    kutu(14.9, y, cevap, "#d8f0d8", genislik=1.6, yukseklik=0.6)
for (y1, _, _), (y2, _, _) in zip(sorular, sorular[1:]):
    ok(11, y1 - 0.45, 11, y2 + 0.45)
    ax.text(11.15, (y1 + y2) / 2, "Hayır", fontsize=8, va="center")
ok(11, 4.15, 11, 3.2)
ax.text(11.15, 3.7, "Hayır", fontsize=8, va="center")
kutu(11, 2.8, "PaaS", "#d8f0d8", genislik=1.6, yukseklik=0.6)

ok(5.8, 4.3, 9.2, 4.9, stil="--")  # senaryo testi karar fonksiyonunu çağırır
ax.text(7.5, 4.9, "her senaryo için\nçağrılır", fontsize=8, ha="center")

plt.tight_layout()
plt.savefig(CIKTI, dpi=150)
plt.close()
