# Mükerrer Gün Revizyonu

Bu sürümde aynı tarihe kaydedilmiş farklı işler artık tamamen geçerli kabul edilir.

## Değişen davranış

- Aynı gün içindeki birden fazla kayıt OJT taslağına birlikte seçilebilir.
- Mükerrer tarih nedeniyle kayıt elenmez veya kırmızı uygunsuzluk gösterilmez.
- Her kayıt, ait olduğu grubun 10 kayıt hedefinde ayrı bir iş olarak sayılır.
- Her iş türünden en az bir kayıt bulunması koşulunda mükerrer tarihli kayıtlar kullanılabilir.
- Aylık minimum 12 ve hedef 13 **farklı gün** koşulu değişmemiştir; aynı tarihteki kayıtlar bu hesapta tek gün oluşturur.
- Algoritma aylık gün hedefini desteklemek için farklı tarihleri önceliklendirir, ancak aynı tarihi yeniden kullanmayı yasaklamaz.

## Değişmeyen koşullar

- Grup 1-4 için en az 10 iş kaydı
- İlgili gruptaki her iş türünden en az bir kayıt
- Grup 5 işlemlerinin optional olması
- Aylık 12 farklı gün alt sınırı ve 13 gün güvenli hedefi
- Geçerli tarih, W/O, referans ve teknik açıklama kontrolleri
- PDF ve Google Drive/Sheet işlemleri

## Kontrol komutları

```bash
npm ci
npm run lint
npm run typecheck
npm run predeploy
```

## Proje temizliği

- Sürüm `1.1.0` olarak güncellendi.
- Aktif olmayan ve `.js` uzantısına rağmen TypeScript sözdizimi içeren eski `App.js`, `legacy/App.legacy.txt` olarak arşivlendi.
- `npm run typecheck` ve tüm kontroller için `npm run check` komutları eklendi.
