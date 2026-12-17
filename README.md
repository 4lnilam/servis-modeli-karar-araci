# Servis Modeli Karar Aracı

BGP 215 dersi, Ö1 projesi (Bulut Temelleri). IaaS, PaaS, SaaS, FaaS (sunucusuz) ve DaaS modellerinde "kim neyi yönetir" sorusunu bir matrisle gösterir, müşterinin yönettiği katman sayısını hesaplar ve kullanıcının cevaplarına göre uygun servis modelini önerir.

## Problem

Bir proje için hangi bulut servis modelinin uygun olduğunu seçmek zordur. Modeller arasındaki temel fark, **müşterinin ne kadar katmanı kendisinin yönettiğidir**. Bu proje:

1. 6 katman (uygulama, veri, işletim sistemi, sunucu, depolama, ağ) × 5 model için sorumluluk matrisini CSV olarak hazırlar,
2. pandas ile müşterinin yönettiği katman sayısını hesaplar, matplotlib ile grafiğini çizer,
3. 4 evet/hayır sorusuna göre model öneren bir fonksiyon (`modeli_oner`) sunar,
4. bu fonksiyonu 3 gerçek senaryo (+2 bonus senaryo) ile test eder.

## Veri kaynağı

Veri seti, bu proje için **kendim hazırladığım eğitim amaçlı bir matristir** (`data/sorumluluk_matrisi.csv`); kişisel veri içermez. Matris aşağıdaki resmî kaynaklara dayanır (metinler kopyalanmamış, özetlenmiştir). Tüm kaynaklara erişim tarihi: **17 Aralık 2026**.

| Kaynak | Bağlantı |
|---|---|
| NIST SP 800-145, The NIST Definition of Cloud Computing | https://csrc.nist.gov/pubs/sp/800/145/final (PDF: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf) |
| Microsoft Learn, Shared responsibility in the cloud | https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility |
| AWS, Shared Responsibility Model | https://aws.amazon.com/compliance/shared-responsibility-model/ |
| AWS Lambda Developer Guide, Security in AWS Lambda | https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html |
| Amazon WorkSpaces Administration Guide, Security in Amazon WorkSpaces | https://docs.aws.amazon.com/workspaces/latest/adminguide/security.html |

IaaS, PaaS ve SaaS sütunları ilk üç kaynakla uyumludur. FaaS ve DaaS sütunları için kaynaklar yalnızca genel ilkeyi verir; bu iki sütun **eğitim amaçlı basitleştirmedir** (ayrıntı: [docs/kaynaklar.md](docs/kaynaklar.md)). **DaaS, "Desktop-as-a-Service" olarak varsayılmıştır.**

## Çalıştırma adımları

```
pip install -r requirements.txt
python servis_modeli_karar_araci.py
```

Soru-cevap modu: `python servis_modeli_karar_araci.py --interaktif`
Akış şemasını yeniden çizmek için: `python docs/akis_semasi_ciz.py`

Kod; `outputs/` klasörüne `katman_sayilari.csv`, `katman_grafigi.png`, `senaryo_sonuclari.csv` ve `senaryo_sonuclari.md` dosyalarını yazar.

## Sonuçlar

### Müşterinin yönettiği katman sayısı

| Model | Müşteri katmanı | Sağlayıcı katmanı |
|---|---|---|
| IaaS | 3 | 3 |
| PaaS | 2 | 4 |
| SaaS | 1 | 5 |
| FaaS | 2 | 4 |
| DaaS | 2 | 4 |

![Katman grafiği](outputs/katman_grafigi.png)

### Senaryo testi

Her senaryonun beklenen modeli, kod çalıştırılmadan önce `data/senaryolar.csv` dosyasına yazılmıştır.

| # | Senaryo | Beklenen | Önerilen | Doğru mu | Müşteri katmanı |
|---|---|---|---|---|---|
| 1 | Okul web sitesi | PaaS | PaaS | Evet | 2 |
| 2 | Mobil oyun (skor tablosu ve bildirim) | FaaS | FaaS | Evet | 2 |
| 3 | Muhasebe programı | SaaS | SaaS | Evet | 1 |
| 4 | Eski yazılımın buluta taşınması (bonus) | IaaS | IaaS | Evet | 3 |
| 5 | Uzaktan çalışan 20 kişilik ekip (bonus) | DaaS | DaaS | Evet | 2 |

5 senaryonun 5'inde öneri beklenenle uyuştu. Bu sonuç, senaryo cevaplarını ben yazdığım için "fonksiyon kurallarım doğru uygulanıyor" anlamına gelir; modelin gerçek hayatta her zaman doğru olduğunu kanıtlamaz.

### Akış şeması

![Akış şeması](docs/akis_semasi.png)

## Sınırlılıklar

1. **Matris basitleştirilmiştir.** Gerçekte sorumluluk çoğu katmanda paylaşımlıdır (ör. IaaS'ta ağ güvenlik duvarı ayarları müşteriye aittir). Matris yalnızca "Müşteri/Sağlayıcı" ayrımı yapar.
2. **PaaS ve FaaS aynı sayıyı (2) verir.** İkisi arasındaki fark (çalışma ve ölçekleme biçimi) 6 katmanlı matriste görünmez.
3. **Katman sayısı tek başına karar kriteri değildir.** Maliyet, performans, uyumluluk ve sağlayıcıya bağımlılık hesaba katılmaz.
4. **Karar fonksiyonu yalnızca 4 evet/hayır sorusuna dayanır.** Gerçek projelerde daha fazla kriter vardır; soru sırası da sonucu etkiler.
5. **FaaS ve DaaS sütunları kaynaklarda katman bazlı verilmemiştir**, benim basitleştirmemdir. DaaS tanımı da bir varsayımdır.
6. **Senaryolar ve beklenen cevaplar bana aittir**, bu yüzden bir ölçüde öznel olabilir.

## Bonus: public, private ve hybrid bulut (3 örnek)

NIST tanımına göre **public bulut** herkesin kullanımına açık, sağlayıcının tesislerinde çalışan altyapıdır; **private bulut** tek bir kuruma ayrılmıştır; **hybrid bulut** birbirinden ayrı iki veya daha fazla altyapının (ör. private ve public) veri ve uygulama taşınabilirliğiyle birbirine bağlanmasıdır.

| Dağıtım | Örnek | Neden |
|---|---|---|
| Public | Herkese açık bir okul duyuru sitesi | Düşük risk, herkesin erişimi gerekir, altyapıyı sağlayıcı yönetir |
| Private | Bir kurumun yalnızca kendi birimlerinin kullandığı iç kayıt sistemi | Hassas veri, erişim tek kuruma ayrılır |
| Hybrid | Bir üniversite: öğrenci kayıtları özel altyapıda, sınav dönemi yoğunluğu için ek hesaplama gücü public bulutta | Hassas veri korunur, yoğun dönemde ölçeklenir (NIST'in "cloud bursting" örneği) |

NIST ayrıca dördüncü bir model olarak **community bulut**u (ortak ihtiyaçları olan bir topluluğa ayrılmış altyapı) tanımlar.

## Klasör yapısı

```
servis_modeli_karar_araci.py   ana kod
data/                          sorumluluk_matrisi.csv, senaryolar.csv
outputs/                       kodun ürettiği CSV, PNG ve MD dosyaları
docs/                          akis_semasi.png, akis_semasi_ciz.py, kaynaklar.md
requirements.txt               pandas, matplotlib
NOTLAR.md                      ne denedim, ne yanlış gitti, nasıl düzelttim
```
