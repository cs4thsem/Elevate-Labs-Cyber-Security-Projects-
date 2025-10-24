# WAVS - Web Application Vulnerability Scanner

A comprehensive web application vulnerability scanner built with Convex and React. WAVS provides automated detection of common web vulnerabilities including XSS, SQL Injection, CSRF, and Local File Inclusion.

## Features

### 🔍 Vulnerability Detection
- **Cross-Site Scripting (XSS)**: Detects reflected XSS vulnerabilities with safe test payloads
- **SQL Injection**: Error-based detection using database error pattern matching
- **CSRF Protection**: Identifies forms missing Cross-Site Request Forgery tokens
- **Local File Inclusion (LFI)**: Detects path traversal and file inclusion vulnerabilities

### 🕷️ Web Crawling
- Intelligent website crawling with configurable depth
- Same-domain restriction for focused scanning
- Form discovery and parameter extraction
- Rate limiting to avoid overwhelming target servers

### 📊 Comprehensive Reporting
- **JSON Export**: Machine-readable format with all technical details
- **HTML Report**: Human-friendly format with remediation guidance
- **PDF Export**: Professional reports for stakeholders (planned)
- CVSS scoring and OWASP Top 10 categorization

### 🛡️ Safety & Ethics
- **Non-destructive by default**: All tests are read-only unless explicitly enabled
- **Permission verification**: Requires explicit confirmation of authorization
- **Rate limiting**: Built-in delays to prevent service disruption
- **Safe payloads**: Uses detection markers instead of harmful code

## Quick Start

### Prerequisites
- Node.js 18+ and npm
- Modern web browser

### Installation

1. **Clone and setup the project:**
```bash
git clone <repository-url>
cd wavs
npm install
```

2. **Deploy to Convex:**
```bash
npx convex dev
```

3. **Start the development server:**
```bash
npm run dev
```

4. **Open your browser:**
Navigate to `http://localhost:5173`

### First Scan

1. **Sign up/Login** using the authentication form
2. **Enter target URL** (ensure you have permission to test)
3. **Configure scan options:**
   - Select payload categories (XSS, SQLi, CSRF, LFI)
   - Set crawl depth (1-3 levels)
   - Enable advanced options if needed
4. **Confirm permissions** and start the scan
5. **View results** in real-time as the scan progresses

## Testing with Vulnerable Applications

### OWASP Juice Shop (Recommended)

```bash
# Run Juice Shop locally
docker run --rm -p 3000:3000 bkimminich/juice-shop

# Scan configuration:
# Target URL: http://localhost:3000
# Payload Categories: XSS, SQLi, CSRF
# Crawl Depth: 2
```

**Expected Findings:**
- Reflected XSS in search functionality
- Missing CSRF tokens on various forms
- Potential SQL injection points

### DVWA (Damn Vulnerable Web Application)

```bash
# Run DVWA locally
docker run --rm -it -p 80:80 vulnerables/web-dvwa

# Access: http://localhost
# Default credentials: admin/password
# Set security level to "Low" for testing

# Scan configuration:
# Target URL: http://localhost/dvwa
# Payload Categories: All
# Crawl Depth: 2
```

## Architecture

### Backend (Convex)
- **Scanner Engine**: Orchestrates crawling, testing, and analysis
- **Crawler**: Discovers URLs and forms using JSDOM
- **Vulnerability Tester**: Injects payloads and captures responses
- **Detectors**: Analyze responses for vulnerability indicators
- **Report Generator**: Creates exportable reports

### Frontend (React + TypeScript)
- **Scan Management**: Create and configure scans
- **Real-time Results**: Live updates during scan execution
- **Filtering & Analysis**: Sort findings by severity and type
- **Export Interface**: Download reports in multiple formats

### Database Schema
```typescript
// Scans table
scans: {
  targetUrl: string,
  status: "running" | "completed" | "failed",
  startedAt: number,
  completedAt?: number,
  maxDepth: number,
  enableDomChecks: boolean,
  enableTimeBasedSql: boolean,
  payloadCategories: string[],
  totalUrls: number,
  totalForms: number,
  findingsCount: number,
  createdBy: Id<"users">
}

// Findings table
findings: {
  scanId: Id<"scans">,
  vulnerabilityType: "XSS" | "SQLi" | "CSRF" | "LFI",
  severity: "Low" | "Medium" | "High" | "Critical",
  confidence: "Low" | "Medium" | "High",
  url: string,
  parameter?: string,
  payload?: string,
  evidence: string,
  cvssScore: number,
  owaspCategory: string,
  detectionType: string,
  requestData: string,
  responseData: string,
  remediationGuidance: string
}
```

## Payload Categories

### XSS Payloads
```javascript
[
  "<WAVS_XSS_DETECT>",           // Safe detection marker
  "javascript:alert('WAVS_XSS')", // JavaScript protocol
  "'\"><WAVS_XSS>",              // Context breaking
  "<script>console.log('WAVS_XSS')</script>", // Script injection
  "<img src=x onerror=alert('WAVS_XSS')>",    // Event handler
  "';alert('WAVS_XSS');//"       // JavaScript context
]
```

### SQL Injection Payloads
```sql
-- Boolean-based
' OR '1'='1
1' OR '1'='1' --

-- Union-based
' UNION SELECT 'WAVS_SQL' --
1; SELECT 'WAVS_SQL' --

-- Error-based
' AND (SELECT COUNT(*) FROM information_schema.tables)>0 --

-- Time-based (opt-in only)
1' AND SLEEP(1) --
```

### LFI Payloads
```
../../../etc/passwd
..\\..\\..\\windows\\system32\\drivers\\etc\\hosts
....//....//....//etc/passwd
php://filter/read=convert.base64-encode/resource=index.php
```

## Detection Methods

### XSS Detection
1. **Direct Reflection**: Payload appears unmodified in response
2. **Encoded Reflection**: Payload appears HTML-encoded
3. **Marker Detection**: Safe markers like `WAVS_XSS_DETECT` found
4. **Context Analysis**: Payload reflected in JavaScript context

### SQL Injection Detection
1. **Error Pattern Matching**: Database error messages in response
2. **Status Code Changes**: HTTP errors after payload injection
3. **Response Length Analysis**: Significant content changes
4. **Boolean Differences**: Logic-based response variations

### CSRF Detection
1. **Token Analysis**: Missing anti-CSRF tokens in state-changing forms
2. **Method Validation**: POST/PUT/DELETE forms without protection
3. **Token Recognition**: Common token field names and patterns

## Security Considerations

### Ethical Usage
- **Only scan systems you own or have explicit written permission to test**
- **Obtain proper authorization before scanning any website**
- **Respect rate limits and avoid disrupting services**
- **Use findings responsibly for security improvement**

### Technical Safeguards
- Non-destructive payloads by default
- Rate limiting between requests
- Same-domain crawling restrictions
- Timeout protection for long-running requests
- Safe payload markers instead of actual exploits

### Legal Compliance
- This tool is for authorized security testing only
- Unauthorized scanning may violate laws and terms of service
- Users are responsible for ensuring proper authorization
- Consider bug bounty programs for legitimate testing

## Development

### Running Tests
```bash
# Install test dependencies
pip install pytest

# Run vulnerability detection tests
python -m pytest tests/test_vulnerability_detection.py -v

# Run all tests
python -m pytest tests/ -v
```

### Adding New Detectors
1. Create detector class in `convex/detectors.ts`
2. Implement detection logic with confidence scoring
3. Add to analyzer in `analyzeResults` function
4. Create test cases in `tests/`

### Custom Payloads
1. Edit `payloads/sample_payloads.json`
2. Add new categories or modify existing ones
3. Update payload selection in scan form
4. Test with vulnerable applications

## API Reference

### Scan Management
```typescript
// Start a new scan
api.scans.startScan({
  targetUrl: string,
  maxDepth: number,
  enableDomChecks: boolean,
  enableTimeBasedSql: boolean,
  payloadCategories: string[]
})

// Get scan results
api.scans.getScan({ scanId: Id<"scans"> })
api.scans.getFindings({ scanId: Id<"scans"> })
```

### Report Generation
```typescript
// Generate report
api.reports.generateReport({
  scanId: Id<"scans">,
  format: "json" | "html" | "pdf"
})
```

## Troubleshooting

### Common Issues

**Scan fails to start:**
- Verify target URL is accessible
- Check network connectivity
- Ensure proper permissions are confirmed

**No findings detected:**
- Target may have proper security controls
- Try different payload categories
- Verify target has dynamic content

**Slow scanning:**
- Reduce crawl depth
- Target may have rate limiting
- Check network latency

### Performance Optimization
- Use crawl depth 1-2 for faster scans
- Limit payload categories to specific tests
- Scan during off-peak hours
- Consider target server capacity

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool is provided for educational and authorized security testing purposes only. Users are solely responsible for ensuring they have proper authorization before scanning any systems. The developers assume no liability for misuse of this tool.
