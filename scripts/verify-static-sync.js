const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = path.resolve(__dirname, '..');
const pairs = [
  ['app.js', 'public/app.js'],
  ['styles.css', 'public/styles.css'],
  ['index.html', 'public/index.html'],
  ['config.js', 'public/config.js'],
  ['sw.js', 'public/sw.js'],
  ['manifest.webmanifest', 'public/manifest.webmanifest'],
  ['icon.svg', 'public/icon.svg'],
];

function digest(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(path.join(root, file))).digest('hex');
}

const mismatches = pairs.filter(([source, published]) => digest(source) !== digest(published));
if (mismatches.length) {
  console.error('Yayın dosyaları eşleşmiyor:');
  mismatches.forEach(([source, published]) => console.error(`- ${source} != ${published}`));
  process.exit(1);
}
console.log('Statik kaynak ve public dosyaları eşleşiyor.');
