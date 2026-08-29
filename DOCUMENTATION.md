# Web Vulnerability Scanner - Complete Documentation

**Version:** 1.0.2  
**Author:** Pratik Acharya  
**License:** MIT  
**Last Updated:** February 2026

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [System Architecture](#system-architecture)
4. [Installation & Setup](#installation--setup)
5. [CLI Usage](#cli-usage)
6. [Web Interface](#web-interface)
7. [Vulnerability Scanners](#vulnerability-scanners)
8. [ML Components](#ml-components)
9. [File Structure](#file-structure)
10. [API Reference](#api-reference)
11. [Configuration](#configuration)
12. [Troubleshooting](#troubleshooting)
13. [Performance & Optimization](#performance--optimization)
14. [Contributing](#contributing)

---

## Project Overview

**Web Vulnerability Scanner** is a comprehensive, extensible security scanning tool that automatically detects common web vulnerabilities in websites. It combines traditional pattern-based scanning with machine learning to provide accurate, low-false-positive vulnerability detection.

### Key Use Cases

- **Security Auditing:** Perform automated security assessments on websites
- **CI/CD Integration:** Include vulnerability scanning in your deployment pipeline
- **Penetration Testing:** Quick reconnaissance tool for identifying attack surfaces
- **Security Compliance:** Generate detailed reports for compliance documentation
- **Research:** Train and evaluate ML models on vulnerability detection

### What Makes It Special

- **Dual Approach:** Pattern-based + ML-enhanced detection
- **Multiple Output Formats:** Console, JSON, HTML, Markdown
- **Low False Positives:** ML-powered context classifier reduces noise
- **Extensible Architecture:** Easy to add new scanners
- **Production-Ready:** Fast, reliable, with proper error handling

---

## Features

### Core Vulnerability Detection

| Vulnerability Type | Detection Method | Confidence | False Positive Rate |
|--------------------|------------------|------------|---------------------|
| **SQL Injection** | Pattern matching + ML classifier | High | Low |
| **XSS (Cross-Site Scripting)** | DOM analysis + payload analysis | High | Low |
| **CSRF (Cross-Site Request Forgery)** | Token detection | Medium | Medium |
| **CSP Misconfiguration** | Header analysis | High | Very Low |
| **SSL/TLS Issues** | Certificate validation | High | Very Low |
| **Security Headers** | Response header analysis | High | Very Low |
| **Directory Traversal** | Path pattern matching | Medium | High |
| **Open Ports** | Network scanning | High | Very Low |

### Advanced Features

✅ **Web Crawling** - Automatically discover and scan linked pages  
✅ **Custom Headers & Cookies** - Support for authenticated scanning  
✅ **Configurable Depth** - Control scan scope  
✅ **ML Confidence Scores** - Know how confident the scanner is  
✅ **Multiple Output Formats** - JSON, HTML, Markdown, Console  
✅ **Concurrent Scanning** - Fast parallel vulnerability checks  
✅ **Risk Scoring** - Automatic severity assessment  
✅ **Detailed Payloads** - See exactly what was tested  

---

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interface Layer                   │
├─────────────────────────────────────────────────────────┤
│  CLI (bin/cli.js)  │  Web UI (public/)  │  Express API  │
├─────────────────────────────────────────────────────────┤
│           Scanner Library (lib/index.js)                 │
├─────────────────────────────────────────────────────────┤
│  Crawler  │  Scanner Engine  │  Reporters  │  ML Service │
├─────────────────────────────────────────────────────────┤
│           8 Vulnerability Scanners (lib/scanners/)       │
├─────────────────────────────────────────────────────────┤
│         ML Inference Engine (ml/src/inference.py)        │
└─────────────────────────────────────────────────────────┘
```

### Component Interaction Flow

```
User Input (URL, Options)
         ↓
    [CLI/Web API]
         ↓
   [lib/index.js]
      ↙      ↘
 [Crawler]  [Scanner]
     ↓          ↓
 [Extract     [Run Individual
  Links]      Scanners]
     ↓          ↓
  [Filter]  [Collect Results]
     ↓          ↓
     └─→ [ML Service] ←─┘
         (Optional)
         ↓
     [Reporters]
    (Format Output)
         ↓
    User Output
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Runtime** | Node.js v18+ | JavaScript execution |
| **Web Framework** | Express.js | HTTP server & API |
| **CLI Framework** | Commander.js | Command-line interface |
| **HTML Parsing** | jsdom | DOM analysis for XSS detection |
| **HTTP Client** | node-fetch | Making HTTP requests |
| **ML Framework** | Python + scikit-learn, XGBoost | Vulnerability prediction |
| **Styling** | Chalk | Console output formatting |
| **UI/UX** | HTML/CSS/JavaScript | Web interface |

---

## Installation & Setup

### Prerequisites

- **Node.js** v18.0.0 or higher
- **Python** 3.7+ (optional, only for ML features)
- **npm** or **yarn** package manager
- Internet connection for scanning

### Quick Start

#### 1. Clone & Install

```bash
git clone https://github.com/pratikacharya1234/Web-Vulnerability-Scanner.git
cd Web-Vulnerability-Scanner
npm install
```

#### 2. Verify Installation

```bash
node bin/cli.js https://example.com
```

Should output scanning progress and results.

### ML Module Setup (Optional)

If you want to use ML-enhanced detection:

#### 1. Install Python Dependencies

```bash
cd ml
pip install -r requirements.txt
```

**Required Python Packages:**
- scikit-learn - ML algorithms
- xgboost - Gradient boosting
- numpy - Numerical computing
- pandas - Data manipulation
- joblib - Model serialization

#### 2. Train Models

```bash
cd training
python prepare_datasets.py    # Generate training data
python train_all_models.py    # Train all 4 models
```

This creates:
- `ml/models/payload_classifier.pkl`
- `ml/models/vulnerability_predictor.pkl`
- `ml/models/anomaly_detector.pkl`
- `ml/models/context_classifier.pkl`

#### 3. Verify ML Setup

```bash
cd ..
python -c "from src.inference import MLInference; ml = MLInference(); print('✓ ML ready')"
```

---

## CLI Usage

### Basic Syntax

```bash
node bin/cli.js <url> [options]
```

### Examples

#### Simple Scan
```bash
node bin/cli.js https://example.com
```

#### Scan with Custom Output
```bash
node bin/cli.js https://example.com --output report.html --format html --open
```

#### Scan Specific Vulnerabilities
```bash
node bin/cli.js https://example.com --only xss,sql
```

#### Authenticated Scan
```bash
node bin/cli.js https://example.com \
  --headers '{"Authorization":"Bearer TOKEN"}' \
  --cookies "session=abc123"
```

#### Deep Crawl
```bash
node bin/cli.js https://example.com --depth 3 --verbose
```

#### ML-Enhanced Scan
```bash
node bin/cli.js https://example.com --ml
```

### Available Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--output` | string | - | Output file path (.json, .html, .md) |
| `--format` | string | `console` | Output format: `json`, `html`, `markdown`, `console` |
| `--only` | string | - | Run only specific scanners (comma-separated: `xss,sql,csrf`) |
| `--exclude` | string | - | Skip specific scanners |
| `--headers` | string | - | Custom headers as JSON |
| `--cookies` | string | - | Request cookies (key=value format) |
| `--depth` | number | 1 | Maximum crawl depth for linked pages |
| `--disable-crawler` | flag | false | Disable automatic link crawling |
| `--timeout` | number | 30000 | Request timeout in milliseconds |
| `--open` | flag | false | Auto-open HTML report in browser |
| `--verbose` | flag | false | Show detailed output in console |
| `--ml` | flag | false | Enable ML-enhanced detection |
| `--user-agent` | string | - | Custom User-Agent string |

### Input Examples

```bash
# Scan with custom user agent
node bin/cli.js https://example.com --user-agent "Mozilla/5.0 (Custom)"

# Scan HTTPS with custom port
node bin/cli.js https://example.com:8443

# Scan with authentication
node bin/cli.js https://api.example.com \
  --headers '{"Authorization":"Bearer eyJhbGc..."}'

# Generate both HTML and JSON reports
node bin/cli.js https://example.com --output report.html --format html
node bin/cli.js https://example.com --output report.json --format json
```

---

## Web Interface

### Starting the Web Server

```bash
npm start
```

Server runs on `http://localhost:3000`

### Web UI Features

1. **URL Input** - Enter target website URL
2. **Options Panel** - Configure:
   - Scanner selection
   - Output format
   - Scan depth
   - Custom headers
   - ML enhancement toggle
3. **Real-time Results** - See findings as they're discovered
4. **Report Export** - Download reports in multiple formats
5. **History** - View previous scan results

### Using the Web API

#### Health Check

```bash
curl http://localhost:3000/ping
# Response: {"status":"ok"}
```

#### Run Scan

```bash
curl -X POST http://localhost:3000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "options": {
      "format": "json",
      "depth": 2,
      "timeout": 30000
    }
  }'
```

#### Response Format

```json
{
  "url": "https://example.com",
  "timestamp": "2026-02-12T10:30:00Z",
  "scanDuration": 5230,
  "vulnerabilities": [
    {
      "type": "xss",
      "severity": "high",
      "confidence": 0.92,
      "location": "/search",
      "payload": "<script>alert('XSS')</script>",
      "description": "Reflected XSS vulnerability found"
    }
  ],
  "stats": {
    "total": 1,
    "critical": 0,
    "high": 1,
    "medium": 0,
    "low": 0
  }
}
```

---

## Vulnerability Scanners

### 1. SQL Injection Scanner (`lib/scanners/sql-injection.js`)

**What it detects:** Unvalidated SQL queries that accept user input

**How it works:**
- Tests various SQL injection payloads
- Checks for error-based detection (SQL syntax errors)
- Tests boolean-based blind SQL injection
- Analyzes time-based responses

**Payloads tested:**
```
' OR '1'='1
'; DROP TABLE users; --
' UNION SELECT NULL --
1' AND SLEEP(5) --
```

**Risk levels:** CRITICAL, HIGH

### 2. XSS (Cross-Site Scripting) Scanner (`lib/scanners/xss.js`)

**What it detects:** JavaScript injection vulnerabilities allowing arbitrary code execution

**How it works:**
- Injects script tags, event handlers, and data URLs
- Analyzes DOM for unescaped user input
- Tests reflected, stored, and DOM-based XSS
- Detects filter bypasses

**Payloads tested:**
```
<script>alert('XSS')</script>
"><script>alert('XSS')</script>
<img src=x onerror="alert('XSS')">
<svg onload="alert('XSS')">
javascript:alert('XSS')
```

**Risk levels:** CRITICAL, HIGH, MEDIUM

### 3. CSRF (Cross-Site Request Forgery) Scanner (`lib/scanners/csrf.js`)

**What it detects:** Forms and endpoints lacking CSRF token protection

**How it works:**
- Crawls for forms
- Checks for CSRF tokens
- Validates token patterns
- Tests state-changing requests

**Checks:**
- Missing CSRF tokens in forms
- Weak token generation
- Token not validated

**Risk levels:** HIGH, MEDIUM

### 4. CSP (Content Security Policy) Scanner (`lib/scanners/csp.js`)

**What it detects:** Missing or misconfigured Content Security Policy headers

**How it works:**
- Parses CSP headers
- Detects unsafe directives
- Checks for wildcard usage
- Identifies missing essential directives

**Dangerous patterns:**
```
default-src 'unsafe-inline'
script-src *
style-src 'unsafe-eval'
```

**Risk levels:** HIGH, MEDIUM

### 5. SSL/TLS Scanner (`lib/scanners/ssl-tls.js`)

**What it detects:** HTTPS/SSL certificate and protocol issues

**How it works:**
- Validates certificate chain
- Checks certificate expiration
- Tests for weak protocols (SSLv3, TLSv1.0)
- Detects missing HSTS header

**Checks:**
- Certificate validity
- Protocol versions
- Cipher strength
- Key exchange algorithms

**Risk levels:** CRITICAL, HIGH, MEDIUM

### 6. Security Headers Scanner (`lib/scanners/header.js`)

**What it detects:** Missing or misconfigured security headers

**Monitored headers:**
| Header | Purpose | Missing Risk |
|--------|---------|--------------|
| `X-Frame-Options` | Clickjacking protection | HIGH |
| `X-Content-Type-Options` | MIME type sniffing | MEDIUM |
| `X-XSS-Protection` | XSS filter enablement | MEDIUM |
| `Strict-Transport-Security` | HTTPS enforcement | HIGH |
| `Referrer-Policy` | Sensitive data leak | LOW |
| `Permissions-Policy` | Feature permissions | MEDIUM |

### 7. Directory Traversal Scanner (`lib/scanners/dir-traversal.js`)

**What it detects:** Path traversal vulnerabilities allowing unauthorized file access

**How it works:**
- Tests various traversal patterns
- Checks for .git, .env, and config files
- Validates error responses
- Tests encoding bypasses

**Payloads tested:**
```
../../../etc/passwd
..%2F..%2F..%2Fetc%2Fpasswd
....//....//etc/passwd
..%00/etc/passwd
```

**Risk levels:** CRITICAL, HIGH

### 8. Port Scanner (`lib/scanners/port.js`)

**What it detects:** Open ports running on the target server

**How it works:**
- Scans common ports
- Identifies running services
- Checks for exposed management interfaces
- Detects outdated services

**Common ports checked:**
```
22 (SSH), 23 (Telnet), 80 (HTTP), 443 (HTTPS),
3306 (MySQL), 5432 (PostgreSQL), 8080 (HTTP Alt),
27017 (MongoDB), 6379 (Redis), 3389 (RDP)
```

**Risk levels:** CRITICAL, HIGH, MEDIUM

---

## ML Components

### Overview

The ML module uses machine learning to enhance vulnerability detection, reduce false positives, and provide confidence scoring.

### ML Models

#### 1. Payload Classifier (`ml/src/payload_classifier.py`)

**Purpose:** Classify input payloads as benign or malicious

**Algorithm:** Random Forest + TF-IDF Vectorization

**Input Features:**
- Character frequency analysis
- Special character patterns
- Keyword detection
- Encoding patterns
- Length statistics

**Output:**
```
{
  "payload": "<script>alert('XSS')</script>",
  "is_malicious": true,
  "confidence": 0.95,
  "risk_score": 0.95
}
```

#### 2. Vulnerability Predictor (`ml/src/vulnerability_predictor.py`)

**Purpose:** Predict if a request/response combo indicates a vulnerability

**Algorithm:** XGBoost Classifier

**Input Features:**
- HTTP method
- Response code
- Response time
- Error messages
- Content size
- Header analysis

**Output:**
```
{
  "is_vulnerable": true,
  "risk_level": "high",
  "confidence": 0.87,
  "probabilities": {
    "sql_injection": 0.92,
    "xss": 0.15,
    "csrf": 0.05
  }
}
```

#### 3. Anomaly Detector (`ml/src/anomaly_detector.py`)

**Purpose:** Detect unusual input patterns that might indicate attacks

**Algorithm:** Isolation Forest

**Input Features:**
- Payload statistics
- Character distribution
- Entropy measurements
- Pattern oddity

**Output:**
```
{
  "is_anomaly": true,
  "anomaly_score": 0.78,
  "explanation": "Unusual character distribution detected"
}
```

#### 4. Context Classifier (`ml/src/context_classifier.py`)

**Purpose:** Reduce false positives by analyzing context

**Algorithm:** Logistic Regression

**Reduces false positives from:**
- Legitimate error messages
- Normal debugging info
- Expected encoded data
- Framework-generated content

**Output:**
```
{
  "is_true_positive": true,
  "false_positive_probability": 0.08,
  "context_factors": {
    "error_handling": "custom",
    "encoding": "url_encoded",
    "framework": "express"
  }
}
```

### Using ML Features

#### Enable ML in CLI

```bash
node bin/cli.js https://example.com --ml
```

#### Enable ML in Code

```javascript
const scanner = require('./lib/index.js');

const results = await scanner.scan('https://example.com', {
  ml: true,  // Enable ML
  mlConfidenceThreshold: 0.7  // Only report high-confidence findings
});
```

#### ML Output Differences

**Without ML:**
```json
{
  "type": "xss",
  "severity": "high",
  "location": "/search",
  "payload": "<script>alert('test')</script>"
}
```

**With ML:**
```json
{
  "type": "xss",
  "severity": "high",
  "location": "/search",
  "payload": "<script>alert('test')</script>",
  "ml_confidence": 0.92,
  "payload_risk": 0.95,
  "context_analysis": {
    "is_true_positive": true,
    "false_positive_probability": 0.08
  },
  "anomaly_score": 0.12
}
```

### ML Model Training

#### Prepare Training Data

```bash
cd ml/training
python prepare_datasets.py
```

Generates:
- `ml/datasets/training_data/payloads.csv`
- `ml/datasets/training_data/requests.csv`

#### Train Individual Models

```bash
# Train specific model
python train_payload_classifier.py
python train_vulnerability_predictor.py
python train_anomaly_detector.py
python train_context_classifier.py

# Or train all at once
python train_all_models.py
```

#### Model Evaluation

Each training script outputs:
- Accuracy score
- Precision/Recall
- F1 score
- Confusion matrix
- Model save location

```
Training Payload Classifier...
Best parameters: {'max_depth': 10, 'n_estimators': 200}
Test Accuracy: 0.8892
Precision: 0.91
Recall: 0.87
Model saved to: ml/models/payload_classifier.pkl
```

#### Custom Model Training

```python
from ml.src.ml_models import PayloadClassifier

# Initialize trainer
classifier = PayloadClassifier()

# Load your data
X_train, y_train = load_custom_data()

# Train
classifier.train(X_train, y_train)

# Save
classifier.save_model('my_model.pkl')
```

---

## File Structure

### Project Tree

```
Web-Vulnerability-Scanner-1.0.2/
│
├── bin/
│   └── cli.js                    # CLI entry point
│
├── lib/
│   ├── index.js                  # Main scanner library
│   ├── scanner.js                # Core scanning engine
│   ├── crawler.js                # Web crawler
│   ├── reporters/
│   │   ├── html-reporter.js      # HTML report generator
│   │   └── markdown-reporter.js  # Markdown report generator
│   └── scanners/                 # Individual vulnerability scanners
│       ├── xss.js
│       ├── sql-injection.js
│       ├── csrf.js
│       ├── csp.js
│       ├── ssl-tls.js
│       ├── header.js
│       ├── dir-traversal.js
│       └── port.js
│
├── ml/                           # Machine Learning module
│   ├── config.py                 # ML configuration
│   ├── requirements.txt           # Python dependencies
│   ├── README.md                 # ML documentation
│   ├── src/
│   │   ├── __init__.py
│   │   ├── inference.py          # ML inference engine
│   │   ├── ml_models.py          # ML model definitions
│   │   ├── payload_classifier.py # Payload classification
│   │   ├── vulnerability_predictor.py
│   │   ├── anomaly_detector.py
│   │   ├── context_classifier.py
│   │   ├── feature_extractor.py  # Feature engineering
│   │   └── data_handler.py       # Data loading/processing
│   ├── training/
│   │   ├── prepare_datasets.py   # Data preparation
│   │   ├── train_all_models.py
│   │   ├── train_payload_classifier.py
│   │   ├── train_vulnerability_predictor.py
│   │   ├── train_anomaly_detector.py
│   │   └── train_context_classifier.py
│   ├── models/                   # Trained model files (.pkl)
│   └── datasets/
│       ├── training_data/        # Training datasets
│       └── test_data/            # Test datasets
│
├── ml_integration/               # JS-Python bridge
│   ├── config.js                 # Integration config
│   └── ml_service.js             # ML service client
│
├── public/                       # Web UI assets
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── server.js                     # Express server
├── package.json                  # Node dependencies
│
├── DOCUMENTATION.md              # This file
├── README.MD                     # Quick start
├── CONTRIBUTING.md               # Contributing guide
├── ML_QUICK_START.md            # ML quick start
├── ML_IMPLEMENTATION_SUMMARY.md  # ML implementation details
├── ML_INTEGRATION_GUIDE.md       # ML integration guide
└── ML_QUICK_REFERENCE.md        # ML API reference
```

### Key Files Explained

| File | Purpose | Lines |
|------|---------|-------|
| `lib/index.js` | Main export point for library usage | ~100 |
| `lib/scanner.js` | Core scanning logic and result aggregation | ~150 |
| `lib/crawler.js` | Recursive web crawler for URL discovery | ~120 |
| `server.js` | Express HTTP server for web interface | ~53 |
| `bin/cli.js` | Command-line interface wrapper | ~200 |
| `ml/src/inference.py` | ML inference engine (Python) | ~300 |
| `ml_integration/ml_service.js` | Bridge between JS and Python ML | ~417 |

---

## API Reference

### Library Usage (Node.js)

#### Basic Import

```javascript
const scanner = require('./lib/index.js');
```

#### Scan Function

```javascript
scanner.scan(url, options)
  .then(results => console.log(results))
  .catch(error => console.error(error));
```

**Parameters:**
- `url` (string) - Target website URL
- `options` (object) - Configuration object

**Returns:** Promise<Object> - Scan results

#### Options Object

```javascript
{
  // Output configuration
  format: 'json',           // 'json', 'html', 'markdown', 'console'
  output: 'report.json',    // Save to file (optional)
  
  // Scanner selection
  only: ['xss', 'sql'],     // Run only these scanners
  exclude: ['port'],        // Skip these scanners
  
  // Request configuration
  headers: {
    'Authorization': 'Bearer token',
    'Custom-Header': 'value'
  },
  cookies: 'session=abc123',
  userAgent: 'Custom-UA',
  
  // Crawling
  depth: 2,                 // Max crawl depth
  disableCrawler: false,    // Enable/disable crawling
  
  // ML features
  ml: false,                // Enable ML enhancement
  mlConfidenceThreshold: 0.7,
  
  // Performance
  timeout: 30000,           // Request timeout (ms)
  concurrency: 5            // Parallel requests
}
```

#### Example Usage

```javascript
const scanner = require('./lib/index.js');

async function scanWebsite() {
  try {
    const results = await scanner.scan('https://example.com', {
      format: 'json',
      depth: 2,
      only: ['xss', 'sql', 'csp'],
      ml: true,
      timeout: 30000
    });
    
    console.log(`Found ${results.vulnerabilities.length} vulnerabilities`);
    results.vulnerabilities.forEach(vuln => {
      console.log(`- ${vuln.type}: ${vuln.severity}`);
    });
  } catch (error) {
    console.error('Scan failed:', error);
  }
}

scanWebsite();
```

### Response Format

```javascript
{
  // Metadata
  url: 'https://example.com',
  timestamp: '2026-02-12T10:30:00Z',
  scanDuration: 5230,           // milliseconds
  
  // Results
  vulnerabilities: [
    {
      type: 'xss',
      severity: 'high',          // 'critical', 'high', 'medium', 'low'
      confidence: 0.92,          // 0.0 - 1.0 (with ML only)
      location: '/search',       // Vulnerable URL/endpoint
      parameter: 'q',            // Affected parameter
      payload: '<script>...',    // Injected payload
      description: 'Reflected XSS...',
      remediation: 'Sanitize user input...',
      
      // ML-specific fields
      ml_enabled: true,
      payload_risk: 0.95,
      context_analysis: {
        is_true_positive: true,
        false_positive_probability: 0.08
      },
      anomaly_score: 0.12
    }
  ],
  
  // Statistics
  stats: {
    total: 1,
    critical: 0,
    high: 1,
    medium: 0,
    low: 0,
    scanned_urls: 3,
    scan_time_seconds: 5.23
  },
  
  // Crawl results
  crawl: {
    discovered: 8,
    scanned: 3,
    urls: ['/', '/search', '/about']
  }
}
```

### REST API (Express Server)

#### POST /scan

Run a vulnerability scan via HTTP

**Request:**
```json
{
  "url": "https://example.com",
  "options": {
    "depth": 2,
    "ml": true,
    "timeout": 30000
  }
}
```

**Response:** Same as Library Response Format

#### GET /ping

Health check endpoint

**Response:**
```json
{ "status": "ok" }
```

---

## Configuration

### Environment Variables

```bash
# Server configuration
PORT=3000                      # Express server port
NODE_ENV=production            # Node environment

# ML configuration
ML_ENABLED=true               # Enable ML features
ML_INFERENCE_TIMEOUT=30000    # Python process timeout
PYTHON_PATH=/usr/bin/python3  # Python executable path

# Logging
DEBUG=web-vuln-scanner:*      # Debug logging pattern

# Scanning
DEFAULT_TIMEOUT=30000         # Default request timeout
DEFAULT_DEPTH=1               # Default crawl depth
```

### Config Files

#### `ml_integration/config.js`

```javascript
module.exports = {
  // Python executable
  pythonBinary: 'python3',
  
  // Model paths
  modelPath: 'ml/models',
  
  // Inference settings
  inferenceTimeout: 30000,
  retryAttempts: 3,
  
  // Batch processing
  batchSize: 10,
  
  // Logging
  debug: false
};
```

#### `ml/config.py`

```python
# ML configuration
MODEL_PATH = 'ml/models'
CONFIDENCE_THRESHOLD = 0.7
BATCH_SIZE = 32

# Training
TRAINING_EPOCHS = 100
VALIDATION_SPLIT = 0.2
RANDOM_STATE = 42
```

### Setting Options Programmatically

```javascript
// CLI configuration
process.env.DEFAULT_TIMEOUT = 45000;
process.env.DEBUG = 'web-vuln-scanner:*';

// Scanner options
const options = {
  timeout: 45000,
  concurrency: 10,
  ml: true,
  mlConfidenceThreshold: 0.75
};
```

---

## Troubleshooting

### Common Issues

#### 1. Scanner Not Finding Vulnerabilities

**Symptoms:** Scan completes with 0 vulnerabilities found

**Solutions:**
- Check if website is reachable: `curl https://example.com`
- Increase crawl depth: `--depth 3`
- Try without crawler: `--disable-crawler`
- Check with verbose output: `--verbose`

```bash
node bin/cli.js https://example.com --verbose --depth 2
```

#### 2. ML Module Not Initializing

**Symptoms:** "ML module not available" warning

**Solutions:**
- Verify Python installation: `python --version`
- Install ML dependencies: `pip install -r ml/requirements.txt`
- Train models: `cd ml/training && python train_all_models.py`
- Check model files exist: `ls ml/models/`

```bash
python --version  # Check Python 3.7+
pip install scikit-learn xgboost numpy pandas joblib
python -c "from ml.src.inference import MLInference; print('✓')"
```

#### 3. Port Scan Timeout

**Symptoms:** Port scanner takes very long

**Solutions:**
- Reduce timeout: `--timeout 5000`
- Disable port scanner: `--exclude port`
- Scan fewer ports (modify `lib/scanners/port.js`)

```bash
node bin/cli.js https://example.com --timeout 10000 --exclude port
```

#### 4. High False Positive Rate

**Symptoms:** Too many vulnerability reports

**Solutions:**
- Enable ML for filtering: `--ml`
- Increase confidence threshold: ML config
- Exclude problematic scanners: `--exclude dir-traversal`

```bash
# With ML confidence filtering
node bin/cli.js https://example.com --ml
```

#### 5. Memory Issues on Large Sites

**Symptoms:** "JavaScript heap out of memory" error

**Solutions:**
- Limit crawl depth: `--depth 1`
- Reduce concurrency: In code, set `concurrency: 2`
- Exclude heavy scanners: `--exclude port`

```bash
node --max-old-space-size=4096 bin/cli.js https://largesite.com --depth 1
```

#### 6. HTTPS Certificate Errors

**Symptoms:** "Certificate verification failed" errors

**Solutions:**
- Update Node.js to latest version
- For testing: `NODE_TLS_REJECT_UNAUTHORIZED=0` (not recommended for production)

```bash
NODE_TLS_REJECT_UNAUTHORIZED=0 node bin/cli.js https://example.com
```

### Debug Logging

Enable detailed logging:

```bash
DEBUG=web-vuln-scanner:* node bin/cli.js https://example.com
```

Or for specific modules:

```bash
DEBUG=web-vuln-scanner:scanner node bin/cli.js https://example.com
DEBUG=web-vuln-scanner:scanner:xss node bin/cli.js https://example.com
```

### Performance Profiling

```bash
# Time a scan
time node bin/cli.js https://example.com

# Memory usage
node --trace-gc bin/cli.js https://example.com

# CPU profiling
node --prof bin/cli.js https://example.com
node --prof-process isolate-*.log > profile.txt
```

---

## Performance & Optimization

### Speed Optimization

#### 1. Reduce Scan Scope

```bash
# Scan only specific scanners
node bin/cli.js https://example.com --only xss,sql

# Disable crawling
node bin/cli.js https://example.com --disable-crawler

# Limit crawl depth
node bin/cli.js https://example.com --depth 1
```

#### 2. Increase Concurrency

```javascript
const scanner = require('./lib/index.js');

const results = await scanner.scan('https://example.com', {
  concurrency: 10,  // Default is 5
  timeout: 15000    // Reduce timeout for faster failures
});
```

#### 3. Disable Slow Scanners

```bash
# Disable port scanner (slowest)
node bin/cli.js https://example.com --exclude port

# Disable SSL/TLS (requires network calls)
node bin/cli.js https://example.com --exclude ssl-tls
```

### Memory Optimization

```bash
# Increase Node.js heap size
node --max-old-space-size=2048 bin/cli.js https://example.com

# Monitor memory
node --expose-gc bin/cli.js https://example.com
```

### Typical Performance Metrics

| Scenario | Time | Memory |
|----------|------|--------|
| Single page, 8 scanners | 3-5 sec | 50-100 MB |
| 5-page crawl, 8 scanners | 15-20 sec | 100-150 MB |
| Large site (10+ pages) | 30-60 sec | 150-300 MB |
| With ML enabled | +5-10 sec | +50 MB |

### Network Performance

- **Timeout:** Default 30s per request
- **Concurrency:** Default 5 parallel requests
- **Retries:** Single attempt (no retry logic)

---

## Contributing

### Development Setup

```bash
git clone https://github.com/pratikacharya1234/Web-Vulnerability-Scanner.git
cd Web-Vulnerability-Scanner
npm install

# For ML development
cd ml
pip install -r requirements.txt
```

### Creating New Scanners

#### Template

```javascript
// lib/scanners/new-scanner.js

module.exports = {
  name: 'new-vulnerability',
  description: 'Detects new vulnerability type',
  
  async scan(url, options = {}) {
    const results = [];
    
    try {
      // Your scanning logic here
      
      results.push({
        type: 'new-vulnerability',
        severity: 'high',
        location: url,
        payload: 'test payload',
        description: 'Vulnerability found'
      });
    } catch (error) {
      console.error('Scanner error:', error);
    }
    
    return results;
  }
};
```

#### Register in `lib/index.js`

```javascript
const newScanner = require('./scanners/new-scanner.js');

// Add to scanner list
```

### Improving ML Models

1. Collect more training data
2. Engineer better features in `ml/src/feature_extractor.py`
3. Try different algorithms in `ml/src/ml_models.py`
4. Retrain: `python ml/training/train_all_models.py`

### Code Style

- Use meaningful variable names
- Comment complex logic
- Handle errors gracefully
- Test with various inputs

### Before Submitting PR

- [ ] Code is tested
- [ ] No breaking changes
- [ ] Documentation updated
- [ ] Follows code style

---

## License

MIT License - See LICENSE file for details

---

## Support & Contact

- **Issues:** GitHub Issues
- **Documentation:** See accompanying MD files
- **Author:** Pratik Acharya

---

## Quick Reference Commands

```bash
# Installation
npm install

# Basic scan
node bin/cli.js https://example.com

# With options
node bin/cli.js https://example.com --format html --output report.html --open

# Web server
npm start

# ML setup
cd ml && pip install -r requirements.txt
python training/train_all_models.py

# Debug
DEBUG=web-vuln-scanner:* node bin/cli.js https://example.com

# Performance
time node bin/cli.js https://example.com --only xss,sql
```

---

**Document Version:** 1.0  
**Last Updated:** February 2026  
**Status:** Complete
