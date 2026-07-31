const http = require('http');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..', 'public');
const port = Number(process.env.PORT || 4173);
const mime = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.txt': 'text/plain; charset=utf-8',
};

const server = http.createServer((request, response) => {
  const rawPath = decodeURIComponent(new URL(request.url, `http://${request.headers.host}`).pathname);
  const relative = rawPath === '/' ? 'index.html' : rawPath.replace(/^\/+/, '');
  const requested = path.resolve(root, relative);
  if (!requested.startsWith(root + path.sep) && requested !== path.join(root, 'index.html')) {
    response.writeHead(403).end('Forbidden');
    return;
  }
  fs.stat(requested, (statError, stat) => {
    const file = !statError && stat.isFile() ? requested : path.join(root, 'index.html');
    fs.readFile(file, (readError, data) => {
      if (readError) {
        response.writeHead(404).end('Not found');
        return;
      }
      response.writeHead(200, {
        'Content-Type': mime[path.extname(file).toLowerCase()] || 'application/octet-stream',
        'Cache-Control': 'no-store',
      });
      response.end(data);
    });
  });
});

server.listen(port, '127.0.0.1', () => {
  console.log(`OJT web uygulaması: http://127.0.0.1:${port}`);
  console.log('Durdurmak için Ctrl+C kullanın.');
});
