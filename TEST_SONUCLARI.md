# Test Sonuçları — v1.1.2

## Başarılı kontroller

- `app.js` JavaScript sözdizimi doğrulandı.
- `public/app.js` JavaScript sözdizimi doğrulandı.
- Kök statik dosyalar ile `public/` yayın dosyalarının SHA-256 içerikleri eşleşiyor.
- Projede yalnızca bir GitHub Pages iş akışı bulunuyor.
- Eski `MÜKERRER · UYGUN DEĞİL` ve `Bu iş için uygun değil - aynı tarih kullanıldı` davranışları kaynak koddan kaldırıldı.
- Yerel statik sunucu ile `index.html` ve güncel `app.js` başarıyla servis edildi.
- Servis çalışanı önbelleği `ojt-is-takip-v12` olarak güncellendi.

## Mükerrer tarih senaryosu

Test verisi:

- Tarih: `2026-07-11`
- Kayıt sayısı: `10`
- İş türleri: Grup 1 içindeki iş türleri

Sonuç:

- Kabul edilen kayıt: `10/10`
- Reddedilen mükerrer kayıt: `0`
- Grup iş hesabına katılan kayıt: `10`
- Aylık farklı gün hesabı: `1 gün`

Bu sonuç, aynı tarihteki bütün işlerin ayrı iş olarak kabul edildiğini; aylık 12-13 gün kuralında ise tarihin bir kez sayıldığını doğrular.

## Ortam sınırı

Tam Expo `npm ci / lint / typecheck` kontrolü çalışma ortamındaki npm paket aynasında `yocto-queue@0.1.0` paketinin bulunmaması nedeniyle tamamlanamadı. Bu hata proje kodundan değil kullanılan paket aynasından kaynaklandı. GitHub Pages üzerinde yayımlanan statik uygulamanın kendi kontrolleri başarıyla tamamlandı.
