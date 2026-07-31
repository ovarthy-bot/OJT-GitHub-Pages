# Revizyon Raporu — v1.1.2

## Düzeltilen sorunlar

1. Statik web uygulaması aynı tarihteki kayıtlardan yalnızca birini uygun kabul ediyordu.
2. Diğer kayıtlar kırmızı satır, “MÜKERRER · UYGUN DEĞİL” rozeti ve ret mesajı alıyordu.
3. Kayıt sırasında gereksiz bir mükerrer tarih onayı isteniyordu.
4. İki ayrı GitHub Pages iş akışı farklı uygulamaları aynı siteye yayımlayabiliyordu.
5. `npm run deploy`, kullanılan kapsamlı web arayüzü yerine Expo `dist` çıktısını hedefliyordu.

## Uygulanan revizyonlar

- Tarih bazlı eleme algoritması kaldırıldı.
- Geçerli tarih ve tanımlı Ek-16 iş türü bulunan bütün kayıtlar kabul edilir.
- Aynı tarihteki her kayıt grup iş adedine ayrı ayrı katılır.
- Kırmızı mükerrer tarih uyarıları ve stilleri kaldırıldı.
- Tarih alanındaki bilgi metni nötr/olumlu biçimde güncellendi.
- Aynı tarih için kayıt onay penceresi kaldırıldı.
- Aylık farklı gün hesabı değiştirilmedi; aynı tarih tek gün sayılır.
- Tek GitHub Pages iş akışı bırakıldı ve `public/` klasörü yayın kaynağı yapıldı.
- `npm run web` kapsamlı statik uygulamayı açacak şekilde düzenlendi.
- Servis çalışanı önbelleği `v11` olarak yükseltildi.
- Kök ve `public` yayın dosyalarının eşleşmesini doğrulayan kontrol eklendi.

## Sürüm

- Paket: `1.1.2`
- Expo yapılandırması: `1.1.2`
- PWA önbelleği: `ojt-is-takip-v12`
