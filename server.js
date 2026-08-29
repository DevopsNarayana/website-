const express = require('express');
const path = require('path');
const bodyParser = require('body-parser');
const scannerLib = require('./lib/index');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(bodyParser.json());
app.use(express.static(path.join(__dirname, 'public')));

// Allow basic CORS for /scan and /ping so frontend can be served separately during development
app.use((req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
  if (req.method === 'OPTIONS') {
    return res.sendStatus(204);
  }
  next();
});

// Lightweight health check so the frontend can verify the backend is available
app.get('/ping', (req, res) => {
  res.json({ status: 'ok' });
});

// POST /scan accepts { url: string, options: object }
app.post('/scan', async (req, res) => {
  const { url, options } = req.body || {};

  if (!url) {
    return res.status(400).json({ error: 'Missing "url" in request body' });
  }

  try {
    // Ensure options is an object
    const scanOptions = Object.assign({}, options || {});

    // Run scanner (uses lib/index.js -> scan(url, options))
    const results = await scannerLib.scan(url, scanOptions);

    // Return full results as JSON
    return res.json(results);
  } catch (error) {
    console.error('Scan failed:', error);
    return res.status(500).json({ error: error.message || 'Scan failed' });
  }
});

app.listen(PORT, () => {
  console.log(`Web Vulnerability Scanner server listening on http://localhost:${PORT}`);
});
