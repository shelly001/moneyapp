const http = require('http');
const fs = require('fs');
const path = require('path');

const BASE = 'C:/Users/User/Desktop/가계부';

const server = http.createServer((req, res) => {
  const relPath = req.url === '/' ? 'index_pdf.html' : req.url.replace(/^\//, '');
  const fp = path.join(BASE, relPath);
  try {
    const data = fs.readFileSync(fp);
    const ext = path.extname(fp);
    const ct = ext === '.html' ? 'text/html; charset=utf-8' : 'text/plain';
    res.writeHead(200, { 'Content-Type': ct, 'Access-Control-Allow-Origin': '*' });
    res.end(data);
  } catch (e) {
    res.writeHead(404);
    res.end('Not found: ' + fp);
  }
});

server.listen(8765, () => {
  console.log('Server running on http://localhost:8765');
});
