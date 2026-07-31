# OJT / Ek-16 Hat Mekanik İş Takip Uygulaması

Bu depo, Google Drive bağlantılı kapsamlı web arayüzünü ve ikincil Expo uygulamasını içerir.
GitHub Pages üzerinde yayımlanan ana uygulama `public/` klasöründeki statik web sürümüdür.

## Mükerrer gün kuralı

- Aynı tarihe birden fazla iş kaydedilebilir.
- Aynı tarihteki her iş ayrı ve geçerli kayıt olarak kabul edilir.
- Mükerrer gün nedeniyle kırmızı uyarı, ret veya otomatik eleme uygulanmaz.
- Grup 1-4 için en az 10 iş ve her zorunlu iş türünden en az bir kayıt koşulu devam eder.
- Aylık minimum 12, hedef 13 **farklı gün** kuralı devam eder. Aynı tarihteki birden fazla iş bu hesapta doğal olarak bir gün sayılır.

## Yerel kullanım

Node.js kurulu bir bilgisayarda:

```powershell
npm run web
```

Uygulama varsayılan olarak `http://127.0.0.1:4173` adresinde açılır. Bu komut için `npm install` gerekmez.
Expo sürümünü ayrıca açmak için:

```powershell
npm install
npm run web:expo
```

## Kontroller

Yalnızca yayımlanan statik uygulamayı doğrulamak için:

```powershell
npm run verify-static
```

Tüm Expo ve statik kontroller için:

```powershell
npm install
npm run check
```

## GitHub Pages

Projede tek bir yayın iş akışı bulunur:

```text
.github/workflows/pages.yml
```

GitHub deposunda **Settings > Pages > Source** alanı `GitHub Actions` olarak seçilmelidir.
`main` dalına gönderilen her değişiklikte `public/` klasörü otomatik yayımlanır.

Manuel olarak `gh-pages` dalına yayınlamak için:

```powershell
npm install
npm run deploy
```

`npm run deploy`, kontrollerden sonra `public/` klasörünü yayımlar.

## Google bağlantısı

Google OAuth istemci bilgisi `config.js` ve `public/config.js` dosyalarında aynı olmalıdır.
`npm run verify-static` bu iki dosyanın ve diğer yayın dosyalarının eşleştiğini kontrol eder.
