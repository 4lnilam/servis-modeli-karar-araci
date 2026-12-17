# Kaynaklar (erişim tarihi: 17 Aralık 2026)

Aşağıdaki sayfalar herkese açık, giriş gerektirmeyen resmî belgelerdir. Metinler kopyalanmamış, kendi cümlelerimle özetlenmiştir. Fiyat ve ürün adları sık değiştiği için her bilginin yanında erişim tarihi verilmiştir.

| # | Kaynak | Bağlantı | Erişim | Matriste/README'de kullanımı |
|---|---|---|---|---|
| 1 | NIST SP 800-145, *The NIST Definition of Cloud Computing* (özet sayfası) | https://csrc.nist.gov/pubs/sp/800/145/final | 2026-12-17 | Bulut modelinin 3 servis modeli (SaaS/PaaS/IaaS) ve 4 dağıtım modeli (public/private/hybrid/community) içerdiğinin dayanağı. Ayrıntılı tanımlar PDF'tedir: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf (bonus bölümünde okunup kullanılacak). |
| 2 | Microsoft Learn, *Shared responsibility in the cloud* | https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility | 2026-12-17 | IaaS/PaaS/SaaS sütunları. Özet: veri her modelde müşterinindir; işletim sistemi IaaS'ta müşteriye, PaaS ve SaaS'ta sağlayıcıya aittir; fiziksel sunucu, ağ ve veri merkezi bulutta sağlayıcıya aittir; uygulama IaaS'ta müşteriye, PaaS ve SaaS'ta paylaşımlıdır. Azure Functions bu sayfada PaaS örneği olarak geçer. |
| 3 | AWS, *Shared Responsibility Model* | https://aws.amazon.com/compliance/shared-responsibility-model/ | 2026-12-17 | IaaS (EC2): konuk işletim sistemi, uygulama ve güvenlik duvarı ayarı müşteride. Soyutlanmış servislerde (S3, DynamoDB) altyapı, işletim sistemi ve platformu sağlayıcı yönetir, veri müşterinindir. |
| 4 | AWS Lambda Developer Guide, *Security in AWS Lambda* | https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html | 2026-12-17 | FaaS sütunu. Sayfa paylaşımlı sorumluluğu anlatır ve müşterinin sorumluluğunun kullanılan servise göre belirlendiğini söyler; katman tablosu vermez. |
| 5 | Amazon WorkSpaces Administration Guide, *Security in Amazon WorkSpaces* | https://docs.aws.amazon.com/workspaces/latest/adminguide/security.html | 2026-12-17 | DaaS sütunu. Aynı paylaşımlı sorumluluk ilkesi; katman tablosu vermez. |

## Dürüst not: matrisin hangi kısmı kaynaklı, hangisi varsayım?

- **IaaS, PaaS, SaaS sütunları:** Kaynak 2 ve 3 ile uyumlu, doğrudan desteklenir.
- **FaaS ve DaaS sütunları:** Kaynak 4 ve 5 yalnızca genel ilkeyi verir (sorumluluk kullanılan servise göre değişir), katman bazlı tablo içermez. Bu iki sütun, kaynak 2'deki PaaS mantığından ve servislerin tanımından çıkarılan **eğitim amaçlı basitleştirmedir**. README'de sınırlılık olarak belirtilecek.
- **DaaS tanımı:** Desktop-as-a-Service olarak varsayılmıştır (Amazon WorkSpaces örnek alınmıştır).
- Matris ikilidir (Müşteri/Sağlayıcı). Kaynaklarda bazı katmanlar "paylaşımlı"dır; bu ayrıntı bilinçli olarak sadeleştirilmiştir.
