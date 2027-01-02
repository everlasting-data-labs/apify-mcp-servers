---
name: web-intelligence-workflows
description: Chain Everlasting Data Labs pure-HTTP MCP tools (ATS hiring intent, domain tech-stack/RDAP/SSL, website contacts & JSON-LD, Apple/Google Play reviews, PDF-to-Markdown/RAG) for B2B account qualification, mobile app regression triage, and document ingestion.
---

# Web Intelligence MCP Workflows

Use the `everlasting-data-suite` Streamable HTTP MCP tools (18 read-only tools across 5 zero-browser Apify Standby servers) directly inside Claude Code. Authentication uses **zero-token RFC 7591 OAuth 2.1** via `https://mcp.apify.com/?tools=...` — sign in once in your browser to unlock Apify's **`$5/mo` free developer credits (no credit card required, ~1,500–5,000+ calls)** without copying an API token. For headless CI or autonomous pipelines, direct Standby endpoints (`https://everlasting-card--<slug>.apify.actor/mcp`) also accept `Authorization: Bearer <APIFY_API_TOKEN>` (or prepaid x402/MPP tokens at `https://agi.apify.com`).

## 1. B2B Account Qualification Pipeline

When asked to qualify a prospect company or list of target domains:

1. **Hiring Intent (`ats-hiring-intent-mcp`):** Call `detect_company_ats` or `get_company_hiring_signals` across Greenhouse, Ashby, Lever, SmartRecruiters, Workable v3, and Recruitee to capture open headcount, hiring velocity score, AI/Enterprise/Security role flags, and median salary bands.
2. **Infrastructure & Security Posture (`domain-techstack-rdap-mcp`):** Call `analyze_domain_stack` (252 tech fingerprints, RFC 9309 `GPTBot`/`ClaudeBot`/`PerplexityBot` AI-crawler readiness, `/llms.txt`, TLS version, A–F Email & HTTP Security grades) and `lookup_domain_rdap` for domain age and registrar telemetry.
3. **Verified Contact & Organization Metadata (`website-contact-schema-jsonld-mcp`):** Call `extract_website_contacts` (depth-1 `/contact`/`/about`/`/imprint`, Cloudflare `data-cfemail` XOR decode, anti-junk filtering) and `extract_schema_jsonld`.
4. **Synthesize:** Produce a concise Markdown account dossier with hiring surge indicators, detected stack, security grades, and verified non-junk contact points.

## 2. Mobile Release Regression Triage

When asked to diagnose mobile app churn, crashes, or competitor weaknesses:

1. **Identify Apps (`appstore-reviews-mcp`):** Call `search_ios_apps` (or pass both Apple App Store ID and Google Play package ID).
2. **Cluster Pain Points:** Call `extract_app_pain_points` with multi-country sweep (`us,gb`) and version-regression comparison to surface spikes in 1–3 star reviews tied to recent releases.
3. **Drill Into Evidence:** Call `get_app_reviews` filtered to `max_rating=3` to quote concrete reproduction clues and UX complaints.

## 3. Public PDF-to-RAG Pipeline

When asked to ingest academic papers, regulatory filings, or invoices from public URLs:

1. **Convert & De-Interleave (`pdf-to-markdown-tables-mcp`):** Call `pdf_url_to_markdown` for 2-column layout de-interleaving, DOI/citation extraction, and token-aware semantic `ragChunks[]`.
2. **Extract Structured Tables:** Call `extract_pdf_tables` for machine-readable JSON/CSV tables ready to write into workspace files or SQLite/DuckDB.

## Cost & Rate Hygiene

- Prefer single-target tools for exploration and `batch_enrich_*` / `batch_convert_pdfs` when processing 3+ URLs or domains.
- Never print or commit `APIFY_API_TOKEN` or `Authorization` headers into repository files or logs.
