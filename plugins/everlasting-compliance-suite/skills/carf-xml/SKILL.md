---
name: carf-xml
description: Validate OECD CARF v2.0 (CARF_OECD), EU DAC8, and EU DAC7 (DPI_OECD) AEOI XML filings, verify 35-country TIN checksums, and convert CSVs to CARF XML offline using the carf-xml CLI.
allowed-tools: Bash, Read, Grep, Glob
---

# OECD CARF v2.0, EU DAC8 & EU DAC7 AEOI XML Validator (`carf-xml`)

Use the MIT-licensed, zero-dependency, XXE-safe Python 3.10+ CLI `carf-xml` ([`everlasting-data-labs/carf-xml`](https://github.com/everlasting-data-labs/carf-xml), PyPI: `carf-xml`) to run local-first pre-flight validation on crypto-asset (CARF v2.0 / EU DAC8) and digital platform (EU DAC7) XML returns without uploading taxpayer PII.

## Prerequisite Check

```bash
command -v carf-xml >/dev/null 2>&1 || pip install carf-xml
```

## Core Commands

### 1. Validate CARF v2.0 / DAC8 or DAC7 XML Filings

```bash
# Auto-detect CARF_OECD (urn:oecd:ties:carf:v2) or DPI_OECD (urn:oecd:ties:dpi:v1)
carf-xml validate filing-2026.xml

# Strict CI gate + SARIF 2.1.0 + JSON + Markdown summary
carf-xml validate "filings/2026/*.xml" \
  --schema auto \
  --strict \
  --sarif carf-results.sarif \
  --json-out carf-report.json \
  --summary-out carf-summary.md
```

### 2. Verify 35-Jurisdiction TIN Checksums Offline

```bash
carf-xml check-tin DE 86095742719
carf-xml check-tin NL 111222333 --json
carf-xml check-tin CH 7561234567897
```

### 3. Convert CSV Rows to OECD CARF v2.0 XML

```bash
carf-xml convert users-2026.csv \
  -o filing-2026.xml \
  --tx-country DE \
  --rx-country DE \
  --period 2026-12-31 \
  --rcasp-name "Example Digital Asset Custody GmbH" \
  --rcasp-in DE-RCASP-2026-0041 \
  --rcasp-nexus CARF801
```

### 4. Generate Clean Synthetic Fixtures for Testing

```bash
carf-xml sample carf-valid -o filing-2026.xml
carf-xml sample carf-broken -o broken-2026.xml
carf-xml sample dac7-valid -o dac7-2026.xml
carf-xml sample csv -o users-2026.csv
```

## Privacy Guardrail

- All TIN, XML, and CSV files contain regulated taxpayer PII — execute strictly locally and never paste real taxpayer TINs or names into external prompts or commits.
