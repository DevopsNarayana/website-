# Web Vulnerability Scanner - Main Code Overview

This file contains the core implementation snippets for the Web Vulnerability Scanner project. It is a convenience document for understanding key architecture points and how modules work together.

## 1) CLI entrypoint (`bin/cli.js`)

- Uses `commander` for CLI options
- Supports output formats: `console` / `json` / `html` / `markdown`
- Invokes library entrypoint `scanner.scan(url, options)`

```js
const { program } = require('commander');
const scanner = require('../lib/index');
const { generateReport } = require('../lib/reporters/html-reporter');
const { saveMarkdownReport } = require('../lib/reporters/markdown-reporter');

program
  .argument('<url>', 'URL to scan')
  .option('-f, --format <format>', 'Output format', 'console')
  .option('--only <modules>', 'scan only specific modules')
  .option('-v, --verbose', 'Verbose output', false)
  .action(async (url, options) => {
    if (options.only) options.modules = options.only;

    const scanOptions = {
      timeout: parseInt(options.timeout),
      scanModules: (options.modules || 'headers,xss,sql,ssl,ports,dirTraversal,csrf,csp').split(','),
      verbose: options.verbose,
      depth: parseInt(options.depth),
      concurrency: parseInt(options.concurrency),
      disableCrawler: options.disableCrawler,
      userAgent: options.userAgent,
      headers: customHeaders
    };

    const results = await scanner.scan(url, scanOptions);
    // ... format + save output ...
  });

program.parse(process.argv);
```

## 2) Library entrypoint (`lib/index.js`)

```js
const Scanner = require('./scanner');

async function scan(url, options = {}) {
  const scanner = new Scanner(url, options);
  return scanner.runScan();
}

module.exports = { scan };
```

## 3) Scanner core (`lib/scanner.js`)

- Normalizes URL
- Initializes `Crawler`
- Runs crawler, then each page scan
- Executes scanner modules in parallel with `Promise.all`
- Aggregates vulnerabilities into summary

```js
class Scanner {
  constructor(url, options = {}) {
    this.url = this.normalizeUrl(url);
    this.options = { timeout: 30000, userAgent: 'WebVulnScanner/1.0', scanModules: ['headers', 'xss', 'sql', 'ssl', 'ports', 'dirTraversal', 'csrf', 'csp'], depth: 1, concurrency: 5, disableCrawler: false, headers: {}, ...options };
    this.results = { url: this.url, timestamp: new Date().toISOString(), scannedUrls: [], summary: { total: 0, high: 0, medium: 0, low: 0, info: 0 }, vulnerabilities: [] };
    this.crawler = new Crawler({ baseUrl: this.url, depth: this.options.depth, concurrency: this.options.concurrency, userAgent: this.options.userAgent, headers: this.options.headers });
  }

  async fetchPage(url = this.url, method = 'GET', data = null) {
    const response = await fetch(url, { method, headers: { 'User-Agent': this.options.userAgent, ...this.options.headers }, timeout: this.options.timeout, redirect: 'follow' });
    const contentType = response.headers.get('content-type') || '';
    let content = '';
    let dom = null;

    if (contentType.includes('text/html')) {
      content = await response.text();
      dom = new JSDOM(content);
    } else {
      content = await response.text();
    }

    return { status: response.status, headers: Object.fromEntries(response.headers), content, dom, url: response.url };
  }

  async runScan() {
    let pagesToScan = [this.url];
    if (!this.options.disableCrawler) {
      const crawledUrls = await this.crawler.crawl();
      pagesToScan = [...new Set([this.url, ...crawledUrls])];
    }

    this.results.scannedUrls = pagesToScan;

    for (const pageUrl of pagesToScan) {
      try {
        const page = await this.fetchPage(pageUrl);
        await this.scanUrl(page, pageUrl);
      } catch (error) {
        this.results.vulnerabilities.push({ type: 'scan_error', url: pageUrl, description: `Error scanning URL: ${error.message}`, severity: 'info' });
      }
    }

    if (this.options.scanModules.includes('ssl')) {
      const sslResults = await sslScanner.scan(this.url);
      this.addResults(sslResults);
    }
    if (this.options.scanModules.includes('ports')) {
      const portResults = await portScanner.scan(this.url);
      this.addResults(portResults);
    }
    return this.results;
  }

  async scanUrl(page, url) {
    const scanPromises = [];
    if (this.options.scanModules.includes('headers')) scanPromises.push(headerScanner.scan(page, url));
    if (this.options.scanModules.includes('xss')) scanPromises.push(xssScanner.scan(page, url));
    if (this.options.scanModules.includes('sql')) scanPromises.push(sqlInjectionScanner.scan(page, url));
    if (this.options.scanModules.includes('dirTraversal')) scanPromises.push(dirTraversalScanner.scan(page, url));
    if (this.options.scanModules.includes('csrf')) scanPromises.push(csrfScanner.scan(page, url));
    if (this.options.scanModules.includes('csp')) scanPromises.push(cspScanner.scan(page, url));

    const results = await Promise.all(scanPromises);
    results.forEach(moduleResults => {
      moduleResults.forEach(result => { if (!result.url) { result.url = url; } });
      this.addResults(moduleResults);
    });
  }

  addResults(moduleResults) {
    const validSeverities = new Set(['high', 'medium', 'low', 'info']);
    moduleResults.forEach(vuln => {
      vuln.severity = vuln.severity && validSeverities.has(vuln.severity) ? vuln.severity : 'info';
      vuln.type = vuln.type || 'unknown';
      this.results.vulnerabilities.push(vuln);
      this.results.summary.total++;
      if (!this.results.summary[vuln.severity] && this.results.summary[vuln.severity] !== 0) this.results.summary[vuln.severity] = 0;
      this.results.summary[vuln.severity]++;
    });
  }
}

module.exports = Scanner;
```

## 4) Crawler (`lib/crawler.js`)

- Depth-limited breadth-first crawl
- Same-host link extraction
- Filter out non-HTML and heavy asset URLs
- Concurrency control via `p-limit`

```js
class Crawler {
  constructor(options = {}) {
    this.baseUrl = options.baseUrl;
    this.baseUrlObj = new URL(this.baseUrl);
    this.depth = options.depth || 1;
    this.concurrency = options.concurrency || 5;
    this.userAgent = options.userAgent || 'WebVulnScanner/1.0';
    this.headers = options.headers || {};
    this.visitedUrls = new Set();
    this.urlsToVisit = new Set([this.baseUrl]);
    this.foundUrls = new Set([this.baseUrl]);
    this.limit = pLimit(this.concurrency);
  }

  async crawl() {
    let currentDepth = 0;
    while (currentDepth < this.depth) {
      const urlsAtCurrentDepth = [...this.urlsToVisit].filter(url => !this.visitedUrls.has(url));
      this.urlsToVisit.clear();
      if (!urlsAtCurrentDepth.length) break;

      const promises = urlsAtCurrentDepth.map(url => this.limit(() => this.visitUrl(url).catch(() => [])));
      await Promise.all(promises);
      currentDepth++;
    }
    return [...this.foundUrls];
  }

  async visitUrl(url) {
    if (this.visitedUrls.has(url)) return [];
    this.visitedUrls.add(url);

    const response = await fetch(url, { headers: { 'User-Agent': this.userAgent, ...this.headers }, timeout: 10000 });
    const contentType = response.headers.get('content-type');
    if (!contentType || !contentType.includes('text/html')) return [];

    const html = await response.text();
    const dom = new JSDOM(html, { url });
    const links = this.extractLinks(dom);
    links.forEach(link => { if (!this.visitedUrls.has(link)) { this.urlsToVisit.add(link); this.foundUrls.add(link); } });
    return links;
  }

  extractLinks(dom) {
    const links = dom.window.document.querySelectorAll('a');
    const foundLinks = [];
    for (let link of links) {
      const href = link.href;
      if (!href || href.startsWith('#') || href.startsWith('javascript:') || href.startsWith('mailto:') || href.startsWith('tel:')) continue;
      const urlObj = new URL(href, this.baseUrl);
      if (urlObj.hostname !== this.baseUrlObj.hostname) continue;

      const fileExtensions = ['.pdf', '.jpg', '.png', '.zip', '.doc'];
      if (fileExtensions.some(ext => urlObj.pathname.toLowerCase().endsWith(ext))) continue;

      urlObj.hash = '';
      foundLinks.push(urlObj.toString());
    }
    return [...new Set(foundLinks)];
  }
}
```

## 5) Example scanner module (`lib/scanners/xss.js`)

```js
async function scan(page, url) {
  const results = [];
  const { content, dom } = page;
  if (!content) return results;

  const urlObj = new URL(url);
  const params = urlObj.searchParams;
  params.forEach((value, param) => {
    if (!value || value.length < 2) return;
    if (content.includes(value)) {
      const context = findContext(content, value);
      let severity = 'medium';
      if (context.inScript || context.inAttribute) severity = 'high';
      results.push({
        type: 'potential_reflected_xss',
        description: `Parameter "${param}" value is reflected in response.${context.inScript ? ' script' : context.inAttribute ? ' attribute' : ''}`,
        recommendation: 'Apply context-sensitive output encoding and CSP',
        severity,
        evidence: `Parameter: ${param}, Value: ${value}`
      });
    }
  });

  if (dom) {
    const scripts = dom.window.document.querySelectorAll('script');
    // ... additional checks for inline event handlers, javascript: links ...
  }

  return results;
}

function findContext(html, str) { /* ... */ }

module.exports = { scan };
```

## 6) Key notes

- `npm install` to install dependencies (`commander`, `chalk`, `ora`, `node-fetch`, `jsdom`, `p-limit`)
- `node bin/cli.js <url> --format html --output report.html`
- `scan()` returns `summary` + `vulnerabilities`.

---

> This README is generated from the actual project source and contains the main/important code sections as requested.
