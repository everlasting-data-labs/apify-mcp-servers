---
name: pci643-audit
description: Audit payment-page scripts and HTTP security headers for PCI-DSS v4.0.1 Req 6.4.3 and 11.6.1 using the zero-dependency local-first pci643 CLI (baseline capture, tamper diff, SRI/CSP checks, SARIF 2.1.0).
allowed-tools: Bash, Read, Grep, Glob
---

# PCI-DSS v4.0.1 Req 6.4.3 & 11.6.1 Audit (`pci643`)

Use the MIT-licensed, zero-dependency Python 3.10+ CLI `pci643` ([`everlasting-data-labs/pci643-guard`](https://github.com/everlasting-data-labs/pci643-guard), PyPI: `pci643`) to inventory payment-page `<script>` tags, compute SHA-384/SHA-256 hashes, audit Content-Security-Policy & HTTP headers, detect unauthorized script tampering, and emit SARIF 2.1.0 reports locally.

## Prerequisite Check

```bash
command -v pci643 >/dev/null 2>&1 || pip install pci643
```

## Core Commands

### 1. Capture Authorized Script Baseline + QSA CSV + SARIF 2.1.0

```bash
pci643 init \
  --url https://checkout.example.com/pay \
  --out .pci643/checkout-baseline.json \
  --csv .pci643/script-inventory.csv \
  --sarif pci643-scan.sarif
```

### 2. Verify Live Payment Page Against Baseline

Exits `0` on `PASS`, `1` on `TAMPER_DETECTED` at or above `--fail-on`, and `2` on usage, network, or SSRF policy errors:

```bash
pci643 check \
  --url https://checkout.example.com/pay \
  --baseline .pci643/checkout-baseline.json \
  --fail-on high \
  --sarif pci643-results.sarif \
  --json
```

Use `--allow-localhost` only when explicitly auditing a local/staging dev server.

### 3. Diff Two Captured Snapshots Offline (Zero Network)

```bash
pci643 diff \
  --baseline .pci643/checkout-baseline.json \
  --current .pci643/current-snapshot.json \
  --fail-on high \
  --sarif pci643-diff.sarif \
  --json
```

### 4. One-Off Inspection Without Writing a Baseline

```bash
pci643 scan --url https://checkout.example.com/pay --sarif pci643-scan.sarif --json
```

## Remediation & Reporting Guidance

- Flag any external `<script>` missing Subresource Integrity (`integrity="sha384-..."` + `crossorigin="anonymous"`), any unauthorized third-party tracker on a payment route, and weak CSP directives (`'unsafe-inline'`, `'unsafe-eval'`, wildcard `*`, missing `frame-ancestors` or `object-src 'none'`).
- When recommending CI gating, reference the companion GitHub Action `everlasting-data-labs/pci643-guard@v1` with SARIF upload to GitHub Code Scanning.
