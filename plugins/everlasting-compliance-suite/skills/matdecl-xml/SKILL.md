---
name: matdecl-xml
description: Parse IPC-1752A/B and IEC 62474 material declaration XML files offline, detect EU 2025/2364 2027 RoHS exemption cliffs, REACH SVHC, and EU PFAS/POPs using the XXE-safe matdecl-xml CLI.
allowed-tools: Bash, Read, Grep, Glob
---

# IPC-1752A/B, IEC 62474 & EU RoHS 2027 Cliff Scanner (`matdecl-xml`)

Use the MIT-licensed, zero-dependency, XXE-safe Python 3.10+ CLI `matdecl-xml` ([`everlasting-data-labs/matdecl-xml`](https://github.com/everlasting-data-labs/matdecl-xml), PyPI: `matdecl-xml`) to scan supplier Full Material Declaration (FMD) XML files locally and flag EU RoHS `(EU) 2025/2364` exemption expirations, REACH SVHC substances, and EU PFAS/POPs restrictions.

## Prerequisite Check

```bash
command -v matdecl >/dev/null 2>&1 || pip install matdecl-xml
```

## Core Commands

### 1. Scan Supplier IPC-1752A/B or IEC 62474 XML Declarations

```bash
# Recursive terminal audit table
matdecl scan ./supplier-fmds/

# Structured JSON audit report with SHA-256 evidence hashes
matdecl scan ./supplier-fmds/ \
  --format json \
  --include-substances \
  -o compliance-audit.json

# Formula-safe CSV exports for parts, substances, and compliance alerts
matdecl scan ./supplier-fmds/ --format csv-parts -o parts.csv
matdecl scan ./supplier-fmds/ --format csv-substances -o substances.csv
matdecl scan ./supplier-fmds/ --format csv-alerts -o alerts.csv
```

### 2. Look Up CAS Numbers & EU RoHS Exemption Cliff Status

```bash
# Screen CAS numbers against RoHS, REACH SVHC, and PFAS/POPs lists
matdecl check-cas "CAS 007439-92-1" 84852-53-9 7440-43-9 9002-84-0

# Check Pack 22 / Pack 27 EU RoHS exemption expiry cliffs (e.g., 6(a), 6(c), 7(a), 7(c)-I)
matdecl check-exemption 6(a) 6(c) 7(c)-I 7(c)-V 7(a)-I
```

### 3. Verify Tool Installation With Built-In Synthetic Demo

```bash
matdecl demo
```

## Audit Triage Checklist

- Prioritize already-expired exemptions (e.g., Annex III `6(a)`) and imminent **June 30, 2027** cliffs (`6(a)-I/II`, `6(b)*`, `6(c)`, `7(a)`, `7(c)-I`) requiring supplier redesign or split-exemption migration.
- Never parse untrusted supplier XML with `xml.etree` DTD expansion; rely on `matdecl`'s built-in XXE/DOCTYPE blocker.
