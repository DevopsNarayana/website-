# ML Integration Guide

## Overview

This guide explains how to integrate the Machine Learning module with the existing Web Vulnerability Scanner codebase.

## Architecture

### Components

1. **Python ML Module** (`/ml`)
   - Four trained ML models
   - Feature extraction engine
   - Inference service
   - Training utilities

2. **Node.js Integration Layer** (`/ml_integration`)
   - `ml_service.js` - Interface to ML models
   - `config.js` - ML configuration
   - `cache.js` - Prediction caching (optional)

3. **Scanner Integration Points**
   - `lib/scanner.js` - Main scanner orchestrator
   - `lib/scanners/*.js` - Individual vulnerability scanners
   - `bin/cli.js` - CLI with ML options

## Integration Steps

### Step 1: Update Scanner Configuration

In `lib/scanner.js`, add ML options to the constructor:

```javascript
constructor(url, options = {}) {
  this.url = this.normalizeUrl(url);
  this.options = {
    // ... existing options
    enableML: options.enableML !== false,
    mlConfidenceThreshold: options.mlConfidenceThreshold || 0.7,
    mlModels: options.mlModels || ['payload_classifier', 'anomaly_detector'],
    filterFalsePositives: options.filterFalsePositives !== false,
    // ... rest of options
  };
  
  // Initialize ML service if enabled
  if (this.options.enableML) {
    const MLService = require('../ml_integration/ml_service');
    this.mlService = new MLService({
      enabled: true,
      mlModulePath: this.options.mlModulePath || './ml'
    });
  }
}
```

### Step 2: Update Vulnerability Results Processing

In `lib/scanner.js`, enhance the `addResults` method:

```javascript
addResults(moduleResults) {
  const validSeverities = new Set(['high', 'medium', 'low', 'info']);

  moduleResults.forEach(async vuln => {
    // ... existing code ...
    
    // Add ML confidence if enabled
    if (this.options.enableML && this.mlService) {
      try {
        const context = {
          type: vuln.type,
          url: vuln.url,
          payload: vuln.evidence || '',
          response_code: 200
        };
        
        const mlClassification = await this.mlService.classifyFinding(context);
        
        if (mlClassification) {
          vuln.ml_classification = mlClassification;
          vuln.ml_confidence = mlClassification.confidence;
          
          // Filter low-confidence false positives
          if (!mlClassification.is_true_positive && 
              mlClassification.confidence > 0.8) {
            vuln.filtered_by_ml = true;
            return; // Skip this finding
          }
        }
      } catch (error) {
        debug(`Error in ML classification: ${error.message}`);
      }
    }
    
    // ... existing code to add to results ...
    this.results.vulnerabilities.push(vuln);
  });
}
```

### Step 3: Update Individual Scanners

For each scanner (e.g., `lib/scanners/xss.js`), add ML enhancement:

```javascript
// At the end of the scan function
async function scan(page, url, mlService) {
  const results = [];
  
  // ... existing detection logic ...
  
  // Enhance with ML if available
  if (mlService && mlService.modelsLoaded) {
    for (const result of results) {
      const classification = await mlService.classifyPayload(
        result.evidence || ''
      );
      
      if (classification) {
        result.ml_payload_classification = classification;
        
        // Boost confidence for malicious classifications
        if (classification.classification === 'malicious') {
          result.ml_confidence_boost = 0.1;
          result.severity = 'high'; // Upgrade severity
        }
      }
    }
  }
  
  return results;
}
```

### Step 4: Update CLI to Accept ML Options

In `bin/cli.js`, add ML command-line options:

```javascript
program
  .option('--enable-ml', 'Enable ML-enhanced vulnerability detection', true)
  .option('--ml-confidence <score>', 'ML confidence threshold (0-1)', '0.7')
  .option('--ml-models <models>', 'Comma-separated ML models to use', 
    'payload_classifier,anomaly_detector,context_classifier')
  .option('--filter-false-positives', 'Filter false positives using ML', true)
  .option('--ml-path <path>', 'Path to ML module', './ml')
  
program.action(async (url, options) => {
  // Parse ML options
  const scanOptions = {
    // ... existing options ...
    enableML: options.enableML,
    mlConfidenceThreshold: parseFloat(options.mlConfidence),
    mlModels: options.mlModels.split(','),
    filterFalsePositives: options.filterFalsePositives,
    mlModulePath: options.mlPath
  };
  
  const results = await scanner.scan(url, scanOptions);
  
  // ... rest of CLI logic ...
});
```

### Step 5: Update Report Generation

In reporters (e.g., `lib/reporters/html-reporter.js`), display ML information:

```javascript
// Add ML confidence to findings
findings.forEach(finding => {
  if (finding.ml_classification) {
    finding.displayConfidence = 
      `${(finding.ml_classification.confidence * 100).toFixed(1)}%`;
    finding.displayClassification = 
      finding.ml_classification.is_true_positive ? 
      '✓ Likely True Positive' : 
      '✗ Likely False Positive';
  }
});

// In HTML template
<td>${finding.displayConfidence || 'N/A'}</td>
<td>${finding.displayClassification || 'N/A'}</td>
```

## Usage Examples

### Example 1: Basic ML-Enhanced Scanning

```bash
# Scan with ML enabled
node bin/cli.js https://example.com --enable-ml --format html --output report.html

# The report will include ML confidence scores for each finding
```

### Example 2: Programmatic Usage

```javascript
const { scan } = require('./lib/index');

const results = await scan('https://example.com', {
  enableML: true,
  mlConfidenceThreshold: 0.75,
  filterFalsePositives: true,
  mlModels: ['payload_classifier', 'anomaly_detector', 'context_classifier']
});

// Results now include ML classifications
results.vulnerabilities.forEach(vuln => {
  console.log(`${vuln.type}: ${vuln.ml_confidence}% confidence`);
  if (vuln.ml_classification) {
    console.log(`  Classification: ${vuln.ml_classification.classification}`);
  }
});
```

### Example 3: Filter Results by Confidence

```javascript
const highConfidenceResults = results.vulnerabilities.filter(v => 
  !v.ml_classification || v.ml_classification.confidence > 0.8
);

console.log(`High confidence findings: ${highConfidenceResults.length}`);
console.log(`Filtered out: ${results.vulnerabilities.length - highConfidenceResults.length}`);
```

## Configuration Management

### Default Configuration

```javascript
// ml_integration/config.js defines defaults
{
  enabled: true,
  inference: {
    cacheEnabled: true,
    cacheTTL: 3600,
    confidenceThreshold: 0.7
  },
  models: {
    payloadClassifier: { enabled: true },
    vulnerabilityPredictor: { enabled: true },
    anomalyDetector: { enabled: true },
    contextClassifier: { enabled: true }
  }
}
```

### Override Configuration

```javascript
// In options passed to scanner
const mlConfig = {
  enabled: true,
  enableCache: false,  // Disable caching for testing
  confidenceThreshold: 0.6,  // Lower threshold
  models: {
    payloadClassifier: false,  // Disable specific model
    anomalyDetector: true
  }
};

const results = await scan(url, { mlConfig });
```

## Performance Considerations

### Caching

The ML service automatically caches predictions:

```javascript
// Same payload analyzed twice - second is cached
const result1 = await mlService.classifyPayload("1' OR '1'='1");
const result2 = await mlService.classifyPayload("1' OR '1'='1");  // From cache

// Clear cache periodically
setInterval(() => mlService.clearCache(), 3600000);  // Every hour
```

### Batch Processing

For multiple findings:

```javascript
// Instead of sequential processing
for (const finding of findings) {
  const result = await mlService.classifyFinding(finding);  // Slow
}

// Use batch processing
const classifications = await Promise.all(
  findings.map(f => mlService.classifyFinding(f))
);
```

## Error Handling

### Graceful Degradation

If ML models fail to load:

```javascript
try {
  await mlService.initialize();
} catch (error) {
  console.warn('ML service failed to initialize:', error);
  // Scanner continues with rule-based detection only
  scanOptions.enableML = false;
}
```

### Timeout Protection

```javascript
// Wrap ML calls with timeout
const withTimeout = (promise, timeoutMs = 5000) => {
  return Promise.race([
    promise,
    new Promise((_, reject) => 
      setTimeout(() => reject(new Error('ML prediction timeout')), timeoutMs)
    )
  ]);
};

try {
  const result = await withTimeout(
    mlService.classifyPayload(payload),
    5000
  );
} catch (error) {
  // Fall back to rule-based decision
  console.debug('ML prediction skipped:', error.message);
}
```

## Testing ML Integration

### Unit Tests

```javascript
// test/ml-integration.test.js
const MLService = require('../ml_integration/ml_service');

describe('MLService', () => {
  let mlService;
  
  before(() => {
    mlService = new MLService({ enabled: true });
  });
  
  it('should classify payloads', async () => {
    const result = await mlService.classifyPayload("1' OR '1'='1");
    expect(result.classification).to.equal('malicious');
  });
  
  it('should detect anomalies', async () => {
    const result = await mlService.detectAnomaly("'; DROP TABLE users; --");
    expect(result.is_anomalous).to.be.true;
  });
});
```

### Integration Tests

```javascript
// Run full scan with ML
const results = await scan(testURL, { enableML: true });
expect(results.vulnerabilities.length).to.be.greaterThan(0);

// Check ML results are present
const withML = results.vulnerabilities.filter(v => v.ml_classification);
expect(withML.length).to.be.greaterThan(0);
```

## Monitoring ML Performance

### Metrics Collection

```javascript
// Collect metrics during scanning
const metrics = {
  totalFindings: 0,
  mlEnhancedFindings: 0,
  highConfidenceFindings: 0,
  falsePositivesFiltered: 0,
  averageConfidence: 0
};

// Update metrics for each finding
results.vulnerabilities.forEach(v => {
  metrics.totalFindings++;
  if (v.ml_classification) {
    metrics.mlEnhancedFindings++;
    if (v.ml_classification.confidence > 0.8) {
      metrics.highConfidenceFindings++;
    }
    if (!v.ml_classification.is_true_positive) {
      metrics.falsePositivesFiltered++;
    }
  }
});

console.log('ML Performance Metrics:', metrics);
```

## Troubleshooting Integration

### Issue: ML models not loading

```bash
# Check Python availability
python --version

# Verify models exist
ls ml/models/

# Check logs
tail logs/ml_module.log
```

### Issue: Slow scanning with ML

```javascript
// Disable specific slow models
const mlConfig = {
  models: {
    payloadClassifier: true,   // Fast
    anomalyDetector: false,    // Slow - disable
    contextClassifier: true,   // Fast
    vulnerabilityPredictor: false  // Skip
  }
};
```

### Issue: Low accuracy of ML predictions

```bash
# Retrain models with better data
cd ml/training
python prepare_datasets.py  # Update datasets.json with real vulnerabilities
python train_all_models.py
```

## Next Steps

1. **Training:** Retrain models with real-world vulnerability data
2. **Tuning:** Adjust ML model hyperparameters for your specific targets
3. **Monitoring:** Track ML prediction accuracy over time
4. **Feedback Loop:** Collect corrections and use them for periodic retraining

---

For detailed ML module documentation, see `ml/README.md`.
