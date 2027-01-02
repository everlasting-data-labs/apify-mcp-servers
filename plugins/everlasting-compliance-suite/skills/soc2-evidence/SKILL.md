---
name: soc2-evidence
description: Collect and audit 28 deterministic AICPA SOC 2 (CC6-CC8) and ISO/IEC 27001:2022 Annex A controls across GitHub SDLC and Cloudflare edge snapshots with SARIF 2.1.0 output using soc2-evidence.
allowed-tools: Bash, Read, Grep, Glob
---

# SOC 2 & ISO/IEC 27001:2022 SDLC Audit Evidence (`soc2-evidence`)

Use the local-first, zero-dependency Python 3.10+ CLI `soc2-evidence` to evaluate **28 deterministic controls** mapped clause-by-clause to **AICPA SOC 2 Trust Services Criteria (`CC6.1`, `CC6.2`, `CC6.3`, `CC6.6`, `CC6.7`, `CC7.1`, `CC7.2`, `CC8.1`)** and **ISO/IEC 27001:2022 Annex A (`A.5.15`, `A.5.17`, `A.8.3`–`A.8.32`)** across GitHub Organization/SDLC/Security settings and Cloudflare edge TLS/WAF/Logpush configurations.

## Availability Check

```bash
command -v soc2-evidence >/dev/null 2>&1 || python3 -m soc2_evidence --help
```

If not yet installed in the local environment, install via `pip install soc2-evidence` (once published) or from the local source checkout (`pip install -e .`).

## Core Commands

### 1. Generate Synthetic Snapshot Fixtures (Compliant vs. Gaps)

```bash
soc2-evidence sample --profile gaps -o snapshot-gaps.json
soc2-evidence sample --profile compliant -o snapshot-compliant.json
```

### 2. Audit a Captured GitHub + Cloudflare Snapshot Offline

```bash
soc2-evidence audit snapshot-gaps.json \
  --sarif soc2-results.sarif \
  --json-out soc2-audit.json \
  --markdown-out soc2-summary.md \
  --csv-out control-matrix.csv \
  --fail-on high
```

### 3. Collect Read-Only Live Telemetry Snapshots (Env-Var Tokens Only)

```bash
# Tokens are read strictly from environment variables (never CLI args)
soc2-evidence collect --org my-github-org --repo my-repo -o live-snapshot.json
soc2-evidence audit live-snapshot.json --sarif soc2-results.sarif --fail-on critical
```

## Control Coverage Map (28 Controls)

- **GitHub Org (`GH-ORG-01`..`05`):** 2FA enforcement, least-privilege base permissions, public repo restriction, SAML SSO, audit log streaming.
- **GitHub SDLC (`GH-SDLC-01`..`10`):** Default branch protection, peer PR approvals, stale approval dismissal, admin enforcement, force-push/deletion blocks, strict CI checks, CODEOWNERS, signed commits, PR segregation of duties, protected prod environments.
- **GitHub Security (`GH-SEC-01`..`05`):** Dependabot alerts/updates, secret scanning + push protection, SAST/code scanning, Critical/High SLA adherence, read-only `GITHUB_TOKEN`.
- **Cloudflare Edge (`CF-ACCT-01`, `CF-TLS-01`..`03`, `CF-DNS-01`, `CF-WAF-01`, `CF-EDGE-01`, `CF-LOG-01`):** MFA & audit retention, Full (strict) SSL, TLS 1.2+ & Always HTTPS, HSTS, DNSSEC, Managed WAF/OWASP CRS/rate limiting, security headers/Zero Trust, Logpush >=90d.

## Security Hygiene

- Pass GitHub/Cloudflare read-only tokens exclusively via environment variables; never echo or write credentials into snapshot JSON or commits.
