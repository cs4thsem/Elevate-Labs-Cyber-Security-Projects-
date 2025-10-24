# WAVS Demo Guide

This guide walks you through testing WAVS with various vulnerable applications to demonstrate its detection capabilities.

## Quick Demo Setup

### Option 1: Simple Python Demo App (Recommended for beginners)

1. **Start the demo application:**
```bash
python demo.py
```

2. **In another terminal, start WAVS:**
```bash
npm run dev
```

3. **Scan the demo app:**
   - Open WAVS in browser (http://localhost:5173)
   - Target URL: `http://localhost:5000`
   - Enable all payload categories
   - Set crawl depth to 2
   - Start scan

**Expected Results:**
- ✅ XSS detected in search functionality
- ✅ SQL Injection detected in login form
- ✅ CSRF vulnerability in profile form
- ✅ LFI detected in file reader

### Option 2: OWASP Juice Shop (Comprehensive testing)

1. **Start Juice Shop:**
```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
```

2. **Scan configuration:**
   - Target URL: `http://localhost:3000`
   - Payload Categories: XSS, SQLi, CSRF
   - Crawl Depth: 2
   - Advanced Options: Disabled (for safety)

**Expected Results:**
- Multiple XSS vulnerabilities in search and review functions
- Missing CSRF tokens on various forms
- Potential SQL injection points

### Option 3: Multiple Vulnerable Apps

1. **Start all demo applications:**
```bash
docker-compose -f docker-compose.demo.yml up -d
```

2. **Available targets:**
   - Juice Shop: http://localhost:3000
   - DVWA: http://localhost:8080 (admin/password)
   - WebGoat: http://localhost:8081
   - Mutillidae: http://localhost:8082

## Detailed Testing Scenarios

### XSS Detection Testing

**Target:** Demo app search function
```
URL: http://localhost:5000/search?q=<WAVS_XSS_DETECT>
Expected: Direct reflection detected
Severity: High
```

**Juice Shop Search:**
```
URL: http://localhost:3000/#/search?q=<script>alert('XSS')</script>
Expected: XSS in search results
Severity: High
```

### SQL Injection Testing

**Target:** Demo app login
```
Payload: admin' OR '1'='1' --
Expected: SQL error or authentication bypass
Severity: High
```

**DVWA SQL Injection:**
```
URL: http://localhost:8080/vulnerabilities/sqli/
Payload: 1' OR '1'='1' --
Expected: Database error messages
Severity: High
```

### CSRF Testing

**Target:** Demo app profile form
```
Form: /profile (POST method)
Expected: Missing CSRF token
Severity: Medium
```

**Juice Shop Forms:**
```
Multiple forms without CSRF protection
Expected: Several CSRF findings
Severity: Medium
```

### LFI Testing

**Target:** Demo app file reader
```
URL: http://localhost:5000/file?file=../../../etc/passwd
Expected: File inclusion attempt
Severity: High (if successful)
```

## Interpreting Results

### Finding Severity Levels

**Critical (9.0-10.0 CVSS)**
- Remote code execution
- Authentication bypass
- Data exfiltration

**High (7.0-8.9 CVSS)**
- Direct XSS reflection
- SQL injection with error messages
- Successful LFI

**Medium (4.0-6.9 CVSS)**
- Encoded XSS reflection
- Missing CSRF tokens
- Information disclosure

**Low (0.1-3.9 CVSS)**
- Potential vulnerabilities
- Configuration issues
- Minor information leaks

### Confidence Levels

**High Confidence**
- Clear vulnerability indicators
- Successful payload execution
- Error messages confirming vulnerability

**Medium Confidence**
- Behavioral changes suggesting vulnerability
- Partial payload reflection
- Suspicious response patterns

**Low Confidence**
- Potential indicators
- Requires manual verification
- May be false positive

## Troubleshooting Demo Issues

### Demo App Won't Start
```bash
# Check if port 5000 is in use
lsof -i :5000

# Kill existing process if needed
kill -9 <PID>

# Try different port
python demo.py --port 5001
```

### Docker Issues
```bash
# Check Docker status
docker ps

# Restart containers
docker-compose -f docker-compose.demo.yml restart

# View logs
docker-compose -f docker-compose.demo.yml logs
```

### WAVS Scan Issues

**No findings detected:**
- Verify target URL is accessible
- Check if application has security controls
- Try different payload categories
- Increase crawl depth

**Scan fails to start:**
- Confirm permission checkbox is checked
- Verify network connectivity
- Check browser console for errors

**Slow scanning:**
- Reduce crawl depth to 1
- Disable advanced options
- Check target server performance

## Advanced Testing

### Custom Payload Testing

1. **Edit payload file:**
```bash
# Edit payloads/sample_payloads.json
# Add custom XSS payloads for specific contexts
```

2. **Test specific vulnerabilities:**
```javascript
// DOM-based XSS
"#<script>alert('DOM-XSS')</script>"

// SQL injection with time delays
"1' AND SLEEP(5) --"

// Advanced LFI
"php://filter/convert.base64-encode/resource=index.php"
```

### Performance Testing

**Large application scanning:**
- Start with depth 1
- Gradually increase depth
- Monitor scan duration
- Check memory usage

**Rate limiting testing:**
- Observe request timing
- Check for 429 responses
- Adjust delay settings if needed

## Security Best Practices

### Before Scanning

1. **Verify authorization:**
   - Own the target system, OR
   - Have written permission, OR
   - Participating in bug bounty program

2. **Check scope:**
   - Confirm target domains
   - Verify allowed testing methods
   - Review any restrictions

3. **Prepare environment:**
   - Use isolated network if possible
   - Document testing activities
   - Have incident response plan

### During Scanning

1. **Monitor impact:**
   - Watch target system performance
   - Stop if issues detected
   - Respect rate limits

2. **Document findings:**
   - Screenshot evidence
   - Record reproduction steps
   - Note potential impact

### After Scanning

1. **Responsible disclosure:**
   - Report findings to appropriate contacts
   - Allow reasonable time for fixes
   - Follow disclosure guidelines

2. **Clean up:**
   - Remove any test files created
   - Clear browser caches
   - Document lessons learned

## Next Steps

After completing the demo:

1. **Review findings** in detail
2. **Export reports** in different formats
3. **Practice remediation** on demo applications
4. **Test on authorized targets** with proper permissions
5. **Contribute improvements** to WAVS project

## Support

If you encounter issues during the demo:

1. Check the troubleshooting section above
2. Review application logs
3. Verify network connectivity
4. Consult the main README.md
5. Open an issue on GitHub with details

Remember: Always use WAVS responsibly and only on systems you're authorized to test!
