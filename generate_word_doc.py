#!/usr/bin/env python3
"""
Generate IEEE Format Word Document for Web Vulnerability Scanner
Creates a professional .docx file ready for distribution
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

def add_heading_with_style(doc, text, level=1):
    """Add a heading with proper style"""
    return doc.add_heading(text, level=level)

def shade_cell(cell, color):
    """Add background color to table cell"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._element.get_or_add_tcPr().append(shading_elm)

def create_title_page(doc):
    """Create the title page"""
    # Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run('WEB VULNERABILITY SCANNER')
    title_run.font.size = Pt(24)
    title_run.font.bold = True
    
    # Subtitle
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.add_run('Design, Implementation, and Machine Learning Integration')
    subtitle_run.font.size = Pt(14)
    
    doc.add_paragraph()
    
    # Details
    details = [
        'Version: 1.0.2',
        'Author: Pratik Acharya',
        f'Date: {datetime.date.today().strftime("%B %d, %Y")}',
        'License: MIT',
        'Document Format: IEEE Standard'
    ]
    
    for detail in details:
        p = doc.add_paragraph(detail)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(6)
    
    doc.add_page_break()

def create_abstract(doc):
    """Create Abstract section"""
    add_heading_with_style(doc, 'Abstract', level=1)
    
    abstract_text = """This document presents a comprehensive technical analysis and documentation of the Web Vulnerability Scanner—a sophisticated JavaScript-based security scanning tool. The system combines traditional pattern-based vulnerability detection with machine learning-enhanced analysis to identify common web vulnerabilities including SQL Injection, XSS, CSRF, CSP misconfigurations, SSL/TLS issues, missing security headers, directory traversal, and open ports. The dual-approach architecture reduces false positives while maintaining high detection accuracy. This document addresses the system architecture, implementation details, ML integration, API specifications, and operational guidelines for practitioners and developers.

Keywords: Web Security, Vulnerability Detection, Machine Learning, Security Scanning, Penetration Testing, JavaScript, Node.js, Python"""
    
    doc.add_paragraph(abstract_text)
    doc.add_page_break()

def create_table_of_contents(doc):
    """Create Table of Contents"""
    add_heading_with_style(doc, 'Table of Contents', level=1)
    
    toc_items = [
        'I. Introduction',
        'II. System Architecture and Design',
        'III. Core Components and Implementation',
        'IV. Vulnerability Detection Methodologies',
        'V. Machine Learning Integration',
        'VI. API Reference and Usage',
        'VII. Performance Analysis and Optimization',
        'VIII. Deployment and Operations',
        'IX. Conclusion and Future Work',
        'Appendix A: Quick Reference',
        'Appendix B: Troubleshooting Guide',
        'Appendix C: Glossary'
    ]
    
    for item in toc_items:
        p = doc.add_paragraph(item, style='List Bullet')
    
    doc.add_page_break()

def create_introduction(doc):
    """Create Introduction section"""
    add_heading_with_style(doc, 'I. INTRODUCTION', level=1)
    
    # Background
    add_heading_with_style(doc, 'A. Background and Motivation', level=2)
    doc.add_paragraph(
        'Web application security has become increasingly critical as organizations migrate core business logic to web-based platforms. According to OWASP, the top 10 web vulnerabilities continue to plague production systems, leading to data breaches, unauthorized access, and financial losses. To address this growing concern, automated security scanning tools have become essential components of secure software development lifecycle (SDLC) practices.'
    )
    
    doc.add_paragraph('Existing tools often suffer from two primary limitations:')
    doc.add_paragraph('High False Positive Rates - Traditional pattern-based scanners generate numerous false alarms', style='List Number')
    doc.add_paragraph('Limited Context Awareness - Pattern matching lacks contextual understanding', style='List Number')
    
    # Proposed Solution
    add_heading_with_style(doc, 'B. Proposed Solution', level=2)
    doc.add_paragraph(
        'The Web Vulnerability Scanner addresses these limitations through a hybrid approach:'
    )
    p = doc.add_paragraph()
    p.add_run('Pattern-Based Detection: ').bold = True
    p.add_run('Establishes baseline vulnerability identification through proven security scanning patterns')
    p = doc.add_paragraph()
    p.add_run('Machine Learning Enhancement: ').bold = True
    p.add_run('Provides confidence scoring, context analysis, and false positive filtering through trained ML models')
    
    # Scope and Objectives
    add_heading_with_style(doc, 'C. Scope and Objectives', level=2)
    doc.add_paragraph('This documentation serves to:', style='List Number')
    doc.add_paragraph('Provide complete technical specifications for system deployment and operation', style='List Bullet')
    doc.add_paragraph('Enable developers to understand and extend the system architecture', style='List Bullet')
    doc.add_paragraph('Guide security practitioners in effective vulnerability scanning', style='List Bullet')
    doc.add_paragraph('Document ML model integration and training procedures', style='List Bullet')

def create_architecture_section(doc):
    """Create System Architecture section"""
    add_heading_with_style(doc, 'II. SYSTEM ARCHITECTURE AND DESIGN', level=1)
    
    add_heading_with_style(doc, 'A. High-Level Architecture', level=2)
    doc.add_paragraph(
        'The Web Vulnerability Scanner employs a layered architecture comprising multiple functional layers.'
    )
    
    # Technology Stack Table
    add_heading_with_style(doc, 'B. Technology Stack', level=2)
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Light Grid Accent 1'
    
    # Header row
    hdr_cells = table.rows[0].cells
    headers = ['Layer', 'Component', 'Technology', 'Version']
    for i, header_text in enumerate(headers):
        hdr_cells[i].text = header_text
        shade_cell(hdr_cells[i], 'D3D3D3')
    
    # Data rows
    stack_data = [
        ('Runtime', 'JavaScript Engine', 'Node.js', 'v18.0.0+'),
        ('Web Framework', 'HTTP Server', 'Express.js', 'v4.18.2+'),
        ('CLI Framework', 'Command Parser', 'Commander.js', 'v9.5.0+'),
        ('HTML Parsing', 'DOM Analysis', 'jsdom', 'v26.1.0+'),
        ('HTTP Client', 'Network Requests', 'node-fetch', 'v2.7.0+'),
        ('ML Framework', 'Scientific Computing', 'Python', 'v3.7+'),
        ('ML Libraries', 'ML Algorithms', 'scikit-learn, XGBoost', 'Latest'),
    ]
    
    for layer, comp, tech, version in stack_data:
        row_cells = table.add_row().cells
        row_cells[0].text = layer
        row_cells[1].text = comp
        row_cells[2].text = tech
        row_cells[3].text = version

def create_vulnerability_scanners(doc):
    """Create Vulnerability Scanners section"""
    add_heading_with_style(doc, 'III. VULNERABILITY DETECTION METHODOLOGIES', level=1)
    
    scanners = [
        {
            'name': 'SQL Injection',
            'description': 'SQL Injection vulnerabilities are detected through three complementary approaches:',
            'methods': [
                'Error-Based Detection: Inject SQL syntax errors and analyze response',
                'Boolean-Based Detection: Inject logic-altering SQL and compare responses',
                'Time-Based Detection: Inject sleep commands and measure response time'
            ],
            'payloads': [
                "' OR '1'='1",
                "'; DROP TABLE users; --",
                "' UNION SELECT NULL --",
                "' AND SLEEP(5) --"
            ]
        },
        {
            'name': 'XSS (Cross-Site Scripting)',
            'description': 'Detection of JavaScript injection vulnerabilities through multiple categories:',
            'methods': [
                'Reflected XSS: User input appears without sanitization',
                'Stored XSS: Payload persists in application database',
                'DOM-Based XSS: Client-side code directly uses user input'
            ],
            'payloads': [
                '<script>alert("XSS")</script>',
                '<img src=x onerror="alert(\'XSS\')">',
                '<svg onload="alert(\'XSS\')">',
                'javascript:alert("XSS")'
            ]
        },
        {
            'name': 'CSRF (Cross-Site Request Forgery)',
            'description': 'Detection of missing or weak CSRF protection through form analysis:',
            'methods': [
                'Form Enumeration: Discover all HTML forms',
                'Token Detection: Search for CSRF token patterns',
                'Token Validation: Verify token cryptographic strength',
                'Request Analysis: Check synchronizer token pattern'
            ],
            'payloads': []
        },
        {
            'name': 'CSP Misconfiguration',
            'description': 'Analysis of Content Security Policy headers for misconfigurations:',
            'methods': [
                'Header Parsing: Extract CSP directives',
                'Directive Analysis: Evaluate script-src, style-src, default-src',
                'Dangerous Pattern Detection: Identify unsafe-inline and unsafe-eval',
                'Recommendation Scoring: Rate CSP effectiveness'
            ],
            'payloads': []
        }
    ]
    
    for scanner in scanners:
        add_heading_with_style(doc, f'A. {scanner["name"]} Detection', level=2)
        doc.add_paragraph(scanner['description'])
        
        if scanner['methods']:
            doc.add_paragraph('Detection Methods:', style='List Number')
            for method in scanner['methods']:
                doc.add_paragraph(method, style='List Bullet')
        
        if scanner['payloads']:
            doc.add_paragraph('Representative Payloads:', style='List Number')
            for payload in scanner['payloads']:
                doc.add_paragraph(payload, style='List Bullet')

def create_ml_section(doc):
    """Create Machine Learning Integration section"""
    add_heading_with_style(doc, 'IV. MACHINE LEARNING INTEGRATION', level=1)
    
    add_heading_with_style(doc, 'A. ML Architecture Overview', level=2)
    doc.add_paragraph(
        'The ML system provides four complementary models to enhance vulnerability detection and reduce false positives.'
    )
    
    models = [
        {
            'name': 'Payload Classifier',
            'algorithm': 'Random Forest + TF-IDF Vectorization',
            'purpose': 'Classify input payloads as benign or malicious',
            'features': [
                'Character frequency analysis',
                'Special character distribution',
                'Keyword presence detection',
                'Entropy calculation',
                'Length statistics'
            ],
            'metrics': {
                'Accuracy': '88.9%',
                'Precision': '91%',
                'Recall': '87%'
            }
        },
        {
            'name': 'Vulnerability Predictor',
            'algorithm': 'XGBoost Classifier',
            'purpose': 'Predict if a request/response indicates a vulnerability',
            'features': [
                'HTTP method analysis',
                'Response code assessment',
                'Response time analysis',
                'Content analysis',
                'Error message detection'
            ],
            'metrics': {}
        },
        {
            'name': 'Anomaly Detector',
            'algorithm': 'Isolation Forest',
            'purpose': 'Detect unusual input patterns potentially indicating attacks',
            'features': [
                'Payload statistics',
                'Character distribution',
                'Entropy measurements',
                'Pattern oddity assessment'
            ],
            'metrics': {}
        },
        {
            'name': 'Context Classifier',
            'algorithm': 'Logistic Regression',
            'purpose': 'Reduce false positives through contextual analysis',
            'features': [
                'Page context analysis',
                'Element type classification',
                'Response header inspection',
                'Framework detection'
            ],
            'metrics': {}
        }
    ]
    
    for i, model in enumerate(models, 1):
        add_heading_with_style(doc, f'B.{i} {model["name"]}', level=2)
        
        p = doc.add_paragraph()
        p.add_run('Algorithm: ').bold = True
        p.add_run(model['algorithm'])
        
        p = doc.add_paragraph()
        p.add_run('Purpose: ').bold = True
        p.add_run(model['purpose'])
        
        doc.add_paragraph('Features:', style='List Number')
        for feature in model['features']:
            doc.add_paragraph(feature, style='List Bullet')

def create_api_reference(doc):
    """Create API Reference section"""
    add_heading_with_style(doc, 'V. API REFERENCE AND USAGE', level=1)
    
    add_heading_with_style(doc, 'A. Library API (Node.js)', level=2)
    
    add_heading_with_style(doc, 'A.1 Primary Export', level=3)
    doc.add_paragraph('const scanner = require("./lib/index.js");')
    
    add_heading_with_style(doc, 'A.2 Main Scan Function', level=3)
    doc.add_paragraph('scanner.scan(url, options) → Promise<ScanResults>')
    
    # Parameters Table
    doc.add_paragraph('Parameters:', style='List Number')
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    headers = ['Parameter', 'Type', 'Description']
    for i, header_text in enumerate(headers):
        hdr_cells[i].text = header_text
        shade_cell(hdr_cells[i], 'D3D3D3')
    
    params = [
        ('url', 'String', 'Target website URL'),
        ('options', 'Object', 'Configuration object'),
        ('options.format', 'string', 'Output format (json, html, markdown, console)'),
        ('options.depth', 'number', 'Crawl depth (0-5), default: 1'),
        ('options.ml', 'boolean', 'Enable ML enhancement, default: false'),
        ('options.timeout', 'number', 'Request timeout in ms, default: 30000'),
    ]
    
    for param, ptype, desc in params:
        row_cells = table.add_row().cells
        row_cells[0].text = param
        row_cells[1].text = ptype
        row_cells[2].text = desc

def create_deployment(doc):
    """Create Deployment section"""
    add_heading_with_style(doc, 'VI. DEPLOYMENT AND OPERATIONS', level=1)
    
    add_heading_with_style(doc, 'A. System Requirements', level=2)
    
    add_heading_with_style(doc, 'A.1 Hardware Requirements', level=3)
    doc.add_paragraph('Minimum:', style='List Number')
    doc.add_paragraph('2 CPU cores', style='List Bullet')
    doc.add_paragraph('2 GB RAM', style='List Bullet')
    doc.add_paragraph('500 MB disk space', style='List Bullet')
    
    doc.add_paragraph('Recommended:', style='List Number')
    doc.add_paragraph('4+ CPU cores', style='List Bullet')
    doc.add_paragraph('4+ GB RAM', style='List Bullet')
    doc.add_paragraph('2+ GB disk space', style='List Bullet')
    
    add_heading_with_style(doc, 'B. Installation and Configuration', level=2)
    
    add_heading_with_style(doc, 'B.1 Node.js Installation', level=3)
    doc.add_paragraph('# Verify Node.js version\nnode --version    # Should be v18.0.0+')
    
    add_heading_with_style(doc, 'B.2 Project Installation', level=3)
    doc.add_paragraph(
        'git clone https://github.com/pratikacharya1234/Web-Vulnerability-Scanner.git\n'
        'cd Web-Vulnerability-Scanner\n'
        'npm install'
    )
    
    add_heading_with_style(doc, 'C. Running the Scanner', level=2)
    
    doc.add_paragraph('CLI Mode:', style='List Number')
    doc.add_paragraph('node bin/cli.js https://target.com --format html --output report.html')
    
    doc.add_paragraph('Web Server Mode:', style='List Number')
    doc.add_paragraph('npm start\n# Access on http://localhost:3000')

def create_appendices(doc):
    """Create Appendices"""
    doc.add_page_break()
    
    # Appendix A
    add_heading_with_style(doc, 'APPENDIX A: QUICK REFERENCE', level=1)
    
    add_heading_with_style(doc, 'A.1 Common Commands', level=2)
    commands = [
        'npm install',
        'node bin/cli.js https://example.com',
        'npm start',
        'DEBUG=web-vuln-scanner:* node bin/cli.js https://example.com'
    ]
    
    for cmd in commands:
        doc.add_paragraph(cmd, style='List Bullet')
    
    add_heading_with_style(doc, 'A.2 Configuration Snippets', level=2)
    doc.add_paragraph(
        'node bin/cli.js https://example.com \\\n'
        '  --ml \\\n'
        '  --depth 2 \\\n'
        '  --format html \\\n'
        '  --output report.html'
    )
    
    # Appendix B
    doc.add_page_break()
    add_heading_with_style(doc, 'APPENDIX B: TROUBLESHOOTING GUIDE', level=1)
    
    issues = [
        ('Module not found', 'Missing npm packages', 'npm install'),
        ('Python not found', 'Python not installed', 'Install Python 3.7+'),
        ('ECONNREFUSED', 'Network connectivity issue', 'Verify target is reachable'),
        ('CERT_HAS_EXPIRED', 'SSL certificate expired', 'Verify certificate validity'),
    ]
    
    for issue, cause, solution in issues:
        p = doc.add_paragraph()
        p.add_run(f'{issue}: ').bold = True
        p.add_run(f'{cause} → {solution}')
    
    # Appendix C
    doc.add_page_break()
    add_heading_with_style(doc, 'APPENDIX C: GLOSSARY', level=1)
    
    terms = [
        ('Anomaly Detection', 'Identification of unusual patterns that deviate from baseline behavior'),
        ('Context Classifier', 'ML model that reduces false positives through contextual analysis'),
        ('CSRF Token', 'Cryptographic token preventing cross-site request forgery attacks'),
        ('DOM', 'Browser\'s programmatic interface to HTML documents'),
        ('Entropy', 'Measure of randomness in data; indicates code complexity'),
        ('False Positive', 'Incorrectly identified vulnerability not actually present'),
        ('Isolation Forest', 'Unsupervised ML algorithm for anomaly detection'),
        ('Payload', 'Data injected into application to test for vulnerabilities'),
        ('XGBoost', 'Gradient boosting algorithm for supervised learning'),
    ]
    
    for term, definition in terms:
        p = doc.add_paragraph()
        p.add_run(f'{term}: ').bold = True
        p.add_run(definition)

def main():
    """Main function to generate complete Word document"""
    print("Generating IEEE Format Word Document...")
    
    doc = Document()
    
    # Set default font for the document
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    
    print("  • Creating title page...")
    create_title_page(doc)
    
    print("  • Creating abstract...")
    create_abstract(doc)
    
    print("  • Creating table of contents...")
    create_table_of_contents(doc)
    
    print("  • Creating introduction...")
    create_introduction(doc)
    doc.add_page_break()
    
    print("  • Creating architecture section...")
    create_architecture_section(doc)
    doc.add_page_break()
    
    print("  • Creating vulnerability scanners section...")
    create_vulnerability_scanners(doc)
    doc.add_page_break()
    
    print("  • Creating ML integration section...")
    create_ml_section(doc)
    doc.add_page_break()
    
    print("  • Creating API reference...")
    create_api_reference(doc)
    doc.add_page_break()
    
    print("  • Creating deployment section...")
    create_deployment(doc)
    
    print("  • Creating appendices...")
    create_appendices(doc)
    
    # Save the document
    output_path = 'Web_Vulnerability_Scanner_Documentation.docx'
    doc.save(output_path)
    
    print(f"\n✓ Document generated successfully: {output_path}")
    print(f"  Location: {output_path}")
    print(f"  Format: Microsoft Word (.docx)")
    print(f"  Ready to open and edit in Microsoft Word!")

if __name__ == '__main__':
    main()
