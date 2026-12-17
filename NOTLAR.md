# NOTLAR

Bu çalışmada yapay zekâ asistanı (Claude Code) ile birlikte çalıştım; kodun ve notların her satırını açıklayabilecek şekilde ilerledim.

## Ne denedim, ne yanlış gitti, nasıl düzelttim

1. NIST SP 800-145 sayfasında yalnızca özet vardı, tanımlar PDF'teydi ve otomatik okuma aracı PDF'in metnini çözemedi. PDF'i tarayıcıda açıp sayfaları ekran görüntüsüyle okudum, servis ve dağıtım modeli tanımlarını oradan doğruladım.
2. AWS Lambda ve WorkSpaces için tahmin ettiğim güvenlik sayfası adreslerinden biri yanlış çıktı (Lambda adresi başka bir sayfaya yönlendirdi). Adresi tahmin etmek yerine sitenin kendi bağlantılarından doğru sayfaları bulup kaynak olarak onları kullandım.
3. Bu iki sayfa katman bazlı bir tablo vermiyordu, yalnızca "sorumluluk kullanılan servise göre değişir" diyordu. Bu yüzden FaaS ve DaaS sütunlarını kaynaklı değil, basitleştirilmiş olarak işaretledim ve `docs/kaynaklar.md` ile README'de belirttim.
4. Kodu Git Bash terminalinde ilk çalıştırdığımda Türkçe karakterler ekranda bozuk göründü, ama CSV ve PNG dosyaları doğruydu. Sorunun yalnızca terminal kodlamasında olduğunu dosyaları açarak doğruladım; çıktı CSV'lerini Excel'de de düzgün açılsın diye `utf-8-sig` ile kaydettim.
5. Matristeki sonuçta PaaS ve FaaS ikisi de 2 katman çıktı. Bunu hata saymadım, çünkü iki modelin farkı bu 6 katmanda yer almıyor; bunu README'ye sınırlılık olarak yazdım.
6. Beklenen senaryo sonuçlarını kodu çalıştırmadan önce CSV'ye yazdım ki test gerçek bir karşılaştırma olsun; 5 senaryonun 5'inde öneri beklenenle uyuştu.
7. Repo herkese açık olduğu için git commit'lerinde gerçek e-postamın görünmemesi gerekiyordu; GitHub'ın no-reply adresini yalnızca bu repoya tanımlayarak ilk commit'ten önce çözdüm.
