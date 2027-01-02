---
name: dora-roi-xbrl
description: Validate EU DORA Register of Information (RoI) EBA DPM 4.0 xBRL-CSV report packages (.zip or directory) and ISO 17442 LEI checksums offline using the zero-dependency dora-roi-xbrl CLI.
allowed-tools: Bash, Read, Grep, Glob
---

# EU DORA RoI EBA DPM 4.0 xBRL-CSV Validator (`dora-roi-xbrl`)

Use the MIT-licensed, zero-dependency Python 3.10+ CLI `dora-roi-xbrl` ([`everlasting-data-labs/dora-roi-xbrl`](https://github.com/everlasting-data-labs/dora-roi-xbrl), PyPI: `dora-roi-xbrl`) to validate EU DORA Register of Information packages (ITS (EU) 2024/2956, EBA DPM 4.0 Errata 5) 100% offline before NCA portal submission (BaFin, CSSF, ACPR, DNB/AFM, CBI).

## Prerequisite Check

```bash
command -v dora-roi >/dev/null 2>&1 || pip install dora-roi-xbrl
```

## Core Commands

### 1. Validate an EBA `xBRL-CSV` `.zip` or Unpacked Directory

```bash
# Human-readable 15-table diagnostic report
dora-roi validate ./filing-package.zip

# Unpacked directory + SARIF 2.1.0 + Markdown summary
dora-roi validate ./unpacked-dora-package/ \
  --sarif dora-roi.sarif \
  --summary-out dora-summary.md

# Strict CI gate (fail on warnings as well as blocking errors) + JSON
dora-roi validate ./filing-package.zip --json --strict
```

### 2. Run Built-In 15-Table Synthetic Self-Test

```bash
dora-roi demo
# Or materialize a compliant sample archive for local testing:
dora-roi demo -o ./dora-roi-demo.zip && dora-roi validate ./dora-roi-demo.zip
```

### 3. Verify ISO 17442 LEI MOD 97-10 Checksums Offline

```bash
dora-roi lei 7LTWFZYICNSX8D621K86 2549000I2PRQGGIGCA75 --json
```

## Common Findings to Fix First

- **Packaging & Encoding (`EBA-PKG-*`):** Strip UTF-8 BOMs, enforce single top-level root folder in `.zip`, canonical lowercase table filenames (`b_01.01.csv`–`b_99.01.csv`), and exact `c0010`…`c0180` headers.
- **EBA Errors 714 / 805 / 807 / 808 & `VR_01`–`VR_12`:** Fix broken `META-INF/reportPackage.json` / `reports/report.json` OIM references, EUID/LEI code-type mismatches (`EBA-QCO-02`), malformed closed-list prefixes (`eba_CT:`, `eba_GA:`, `eba_qCO:`), and orphaned cross-table keys.
- All checks execute strictly locally — confidential ICT vendor registers never leave the machine.
