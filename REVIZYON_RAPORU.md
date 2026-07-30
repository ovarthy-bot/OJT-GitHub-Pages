# Revizyon ve Analiz Raporu — v1.1.0

## Tespit edilen temel sorunlar

1. Aktif OJT seçim algoritması aynı tarihi daha önce seçilmişse sonraki kaydı tamamen eliyordu.
2. Zorunlu iş türü eşleştirmesi, her iş türünü farklı bir tarihe bağlamaya çalıştığı için aynı gün yapılan geçerli işler grup hedeflerine dahil edilemiyordu.
3. Grup kartlarında mevcut kapasite, kayıt sayısı yerine benzersiz gün sayısıyla gösteriliyordu.
4. Proje kökündeki `App.js` aktif giriş dosyası değildi ve `.js` uzantısına rağmen TypeScript sözdizimi içerdiğinden lint/derleme araçlarında karışıklık oluşturuyordu.
5. TypeScript kontrolü için yalnız `npx tsc --noEmit` önerildiğinden, bağımlılıklar kurulmadan çalıştırıldığında yanlış `tsc` paketinin indirilmesi mümkündü.

## Uygulanan revizyonlar

- Aynı tarihteki farklı kayıtların OJT taslağına birlikte seçilmesine izin verildi.
- Mükerrer tarih, uygunluk reddi veya kırmızı uyarı nedeni olmaktan çıkarıldı.
- Farklı tarihleri tercih eden puanlama korundu; bu yalnız aylık 12–13 farklı gün hedefine yardımcı olur, kayıtları engellemez.
- Grup 1–4 için 10 kayıt ve her iş türünden en az bir kayıt koşulları korunmuştur.
- Aylık minimum 12 ve hedef 13 farklı gün koşulu korunmuştur; aynı gün içindeki birden fazla iş aylık hesapta tek gün sayılır.
- Grup ekranlarındaki mevcut kapasite artık seçilebilir kayıt sayısını gösterir.
- Sürüm `1.1.0` olarak güncellendi.
- Aktif olmayan `App.js`, `legacy/App.legacy.txt` olarak arşivlendi.
- `npm run typecheck` ve `npm run check` komutları eklendi.
- README ve kural dokümanı yeni davranışla uyumlu hale getirildi.

## Doğrulama sonucu

Gerçek seçim fonksiyonlarıyla oluşturulan test senaryosu:

- Tarih: tüm 10 kayıt için `04/Jul/2026`
- Grup: Grup 1
- İş türleri: Task 1 ve Task 2 mevcut
- Sonuç: `10/10` kayıt seçildi
- Eksik iş türü: yok
- Seçilebilir kayıt: `10`
- Aylık farklı gün: `1`

TypeScript/TSX sözdizimi ve proje JSON dosyaları ayrıca doğrulanmıştır.

## Kullanım

```powershell
cd PROJE_KLASORU
npm install
npm run check
npm run web
```

GitHub Pages için:

```powershell
npm run deploy
```
