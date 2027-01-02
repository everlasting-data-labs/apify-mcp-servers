# Everlasting Data Labs — Live Pure-HTTP MCP & REST Intelligence Servers (`v1.2.2`)

[![Official MCP Registry](https://img.shields.io/badge/Official_MCP_Registry-v1.1.0_6%2F6_Active-2ea44f)](https://registry.modelcontextprotocol.io/v0.1/servers?search=everlasting-data-labs&version=latest)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/apify-intelligence-suite/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/apify-intelligence-suite)
[![Dify Marketplace](https://img.shields.io/badge/Dify_Marketplace-Live_Plugin-155eef)](https://marketplace.dify.ai/plugins/everlasting-data-labs/everlasting_data_mcp_suite)
[![Transport](https://img.shields.io/badge/Transport-Streamable_HTTP_%2Fmcp-0969da)](#client-quickstart-configs)
[![Apify Publisher](https://img.shields.io/badge/Apify_Store-everlasting__card-ff9013)](https://apify.com/everlasting_card)
[![Postman Public Collection](https://img.shields.io/badge/Postman-37_Live_Requests-ff6c37)](https://www.postman.com/everlasting-data-labs/everlasting-data-labs-mcp-pure-http-apis/overview)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Five zero-browser, pure-HTTP **Model Context Protocol (MCP) Streamable HTTP (`/mcp`)** and REST intelligence servers hosted on Apify Standby ([`everlasting_card`](https://apify.com/everlasting_card)), published on the **Official MCP Registry** (`io.github.everlasting-data-labs/*`, `v1.1.0`), live on the [**Dify Plugin Marketplace**](https://marketplace.dify.ai/plugins/everlasting-data-labs/everlasting_data_mcp_suite), and independently scored on [**Glama Remote Connectors**](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/apify-intelligence-suite).

- **Zero headless browser overhead:** Sub-second pure-HTTP execution (no Playwright/Chromium timeouts, no residential proxy fees).
- **One unified endpoint or individual Standby servers:** Connect all 5 live servers at once via Apify's unified MCP gateway (`https://mcp.apify.com/?tools=...`), or point directly at any individual Standby `/mcp` endpoint.
- **Transparent Pay-Per-Event (PPE) billing:** Pay strictly per successful MCP tool call or enriched record (`$0` on failed runs), with Apify's `$5/mo` free developer credits and automatic Bronze–Diamond tier discounts (up to 40% off at Gold+).

---

## Live `v1.2` Server Comparison & Transparent PPE Pricing

| # | Server, Store Page & Glama Connector | Live Streamable HTTP Endpoint (`/mcp`) | `v1.2` Flagship Capabilities & MCP Tools (18 Total, `readOnlyHint: true`) | Base PPE Pricing (Gold+ Tier) |
| :-: | :--- | :--- | :--- | :--- |
| **1** | [**App Store & Google Play Reviews Analyzer**](https://apify.com/everlasting_card/appstore-reviews-mcp)<br>[![Glama](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/appstore-reviews-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/appstore-reviews-mcp) · [Docs](https://everlasting-data-labs.github.io/apify-mcp-servers/appstore-reviews-mcp/) | `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp` | **Dual Google Play Store + Apple App Store** reviews, 5-star histograms, multi-country sweep & `versionRegressionAlert`.<br>Tools: `search_mobile_apps`, `get_app_reviews`, `get_google_play_reviews`, `extract_app_pain_points`, `search_ios_apps` | MCP call `$0.003` (`$0.0018`) · Review `$0.00025` (`$0.00015`) · Pain-point report `$0.01` (`$0.006`) |
| **2** | [**Website Contact Info, Socials & Schema.org JSON-LD**](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp)<br>[![Glama](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp) · [Docs](https://everlasting-data-labs.github.io/apify-mcp-servers/website-contact-schema-jsonld-mcp/) | `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp` | **Depth-1 priority `/contact`, `/about`, `/imprint` crawl**, Cloudflare `data-cfemail` XOR decoder, anti-junk email classifier, `/llms.txt` & flat CRM columns.<br>Tools: `extract_website_contacts`, `extract_schema_jsonld`, `batch_enrich_websites` | MCP call `$0.003` (`$0.0018`) · Website enriched `$0.0015` (`$0.0009`) |
| **3** | [**Domain Tech-Stack, RDAP, DNS & SSL Intelligence**](https://apify.com/everlasting_card/domain-techstack-rdap-mcp)<br>[![Glama](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/domain-techstack-rdap-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/domain-techstack-rdap-mcp) · [Docs](https://everlasting-data-labs.github.io/apify-mcp-servers/domain-techstack-rdap-mcp/) | `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp` | **252 tech-stack fingerprints**, RFC 9309 AI-crawler (`GPTBot`/`ClaudeBot`/`PerplexityBot` + `/llms.txt`), `A–F` Email & HTTP Security grades, IANA RDAP & TLS audit.<br>Tools: `analyze_domain_stack`, `lookup_domain_rdap`, `batch_enrich_domains` | MCP call `$0.003` (`$0.0018`) · Domain stack `$0.0015` (`$0.0009`) · RDAP `$0.0008` (`$0.0005`) |
| **4** | [**PDF to LLM Markdown, Tables & RAG Chunks**](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp)<br>[![Glama](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp) · [Docs](https://everlasting-data-labs.github.io/apify-mcp-servers/pdf-to-markdown-tables-mcp/) | `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp` | **2-column academic/financial layout de-interleaving**, citations/DOIs/key-value extraction, JSON/CSV tables & token-aware semantic `ragChunks[]`.<br>Tools: `pdf_url_to_markdown`, `extract_pdf_tables`, `batch_convert_pdfs` | MCP call `$0.003` (`$0.0018`) · Document `$0.0025` (`$0.0015`) · Page `$0.0001` (`$0.00006`) |
| **5** | [**ATS Jobs & Hiring Intent (6 Pure-HTTP Engines)**](https://apify.com/everlasting_card/ats-hiring-intent-mcp)<br>[![Glama](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/ats-hiring-intent-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/ats-hiring-intent-mcp) · [Docs](https://everlasting-data-labs.github.io/apify-mcp-servers/ats-hiring-intent-mcp/) | `https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp` | **6 pure-HTTP ATS engines (Greenhouse, Ashby, Lever, SmartRecruiters, Workable v3, Recruitee)**, AI/Enterprise/Security hiring-intent flags & median salary.<br>Tools: `search_ats_jobs`, `get_company_hiring_signals`, `detect_company_ats`, `list_curated_companies` | MCP call `$0.003` (`$0.0018`) · Job `$0.001` (`$0.0006`) · Signal `$0.005` (`$0.003`) |

> **Unified 5-Server MCP Endpoint:** Load all 5 live servers through a single connection via `https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp`
>
> **Hosted Documentation Portal:** [https://everlasting-data-labs.github.io/apify-mcp-servers/](https://everlasting-data-labs.github.io/apify-mcp-servers/) · **Zero-Dependency Python Suite Cookbook:** [`cookbooks/apify-mcp-suite-recipes/`](./cookbooks/apify-mcp-suite-recipes/)

---

## 1-Click Live Public Example Tasks on Apify Store (16 Ready-to-Run Examples)

Test live datasets or clone pre-configured runs immediately with Apify's **`$5/mo` free developer credits (no credit card required)**:

- **`appstore-reviews-mcp`:** [1-Star Pain Points](https://apify.com/everlasting_card/appstore-reviews-mcp/examples/google-play-app-store-one-star-pain-points) · [1-Star Bug & Churn Monitor](https://apify.com/everlasting_card/appstore-reviews-mcp/examples/google-play-ios-1star-bug-churn-monitor) · [Competitor Feature Requests](https://apify.com/everlasting_card/appstore-reviews-mcp/examples/competitor-app-feature-request-extractor) · [Release Regression Tracker](https://apify.com/everlasting_card/appstore-reviews-mcp/examples/mobile-app-release-regression-tracker)
- **`website-contact-schema-jsonld-mcp`:** [JSON-LD & Public Contacts](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp/examples/extract-website-jsonld-schema-public-contacts) · [B2B Agency Lead Enricher](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp/examples/b2b-agency-lead-contact-social-enricher) · [E-Commerce JSON-LD Auditor](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp/examples/ecommerce-jsonld-product-price-auditor) · [SaaS Trust & `/llms.txt` Extractor](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp/examples/saas-website-trust-compliance-extractor)
- **`domain-techstack-rdap-mcp`:** [Full Tech Stack & RDAP Audit](https://apify.com/everlasting_card/domain-techstack-rdap-mcp/examples/detect-domain-tech-stack-security-rdap) · [Shopify/Stripe/HubSpot Classifier](https://apify.com/everlasting_card/domain-techstack-rdap-mcp/examples/shopify-stripe-hubspot-techstack-classifier) · [RDAP Expiry & DMARC Auditor](https://apify.com/everlasting_card/domain-techstack-rdap-mcp/examples/domain-rdap-expiry-dmarc-security-auditor) · [Cloud, CDN & AI-Bot Fingerprinter](https://apify.com/everlasting_card/domain-techstack-rdap-mcp/examples/b2b-prospect-cloud-cdn-fingerprinter)
- **`pdf-to-markdown-tables-mcp`:** [PDF to RAG Markdown & Tables](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp/examples/convert-public-pdf-to-rag-markdown-tables) · [Financial Report Table Extractor](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp/examples/financial-report-pdf-table-markdown-extractor) · [Multi-Column Academic RAG Chunker](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp/examples/rag-multi-column-academic-pdf-chunker) · [Invoice & Filing Table Parser](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp/examples/invoice-sec-filing-structured-table-parser)

---

## Authentication

All endpoints authenticate via Apify OAuth (on `mcp.apify.com`) or standard HTTP Bearer header:

```http
Authorization: Bearer YOUR_APIFY_API_TOKEN
```

- **Human developers:** Get a free Apify API token (`$5/mo` free credits included) at [Apify Console → Settings → API & Integrations](https://console.apify.com/settings/integrations).
- **Autonomous AI agents (x402 / MPP / USDC):** Acquire a prepaid Apify API token programmatically with USDC at [https://agi.apify.com](https://agi.apify.com).

---

## Client Quickstart Configs

### 0. Claude Code Plugin Marketplace (1-Command Install — 8 Plugins & 7 Agent Skills)

Install the unified 5-server Apify MCP suite, the **zero-API-key local-first Compliance CLI Skills** (`pci643`, `dora-roi-xbrl`, `matdecl-xml`, `carf-xml`, `soc2-evidence`), the **MCP Streamable HTTP Probe skill** (`mcp-http-probe`), or any individual server directly from this repository's native Claude Code marketplace (`.claude-plugin/marketplace.json`):

```bash
claude plugin marketplace add everlasting-data-labs/apify-mcp-servers

# Option A: Full 5-server Apify MCP Intelligence Suite + multi-tool workflow skill
claude plugin install everlasting-data-suite@everlasting-data-labs

# Option B: Zero-API-key local-first Regulatory Compliance CLI skills (PCI-DSS, DORA, RoHS, CARF/DAC8, SOC 2)
claude plugin install everlasting-compliance-suite@everlasting-data-labs

# Option C: Zero-API-key MCP Streamable HTTP endpoint probe & schema linter skill
claude plugin install mcp-http-probe@everlasting-data-labs
```

Individual single-server MCP plugins are also available (`appstore-reviews-mcp`, `website-contact-schema-jsonld-mcp`, `domain-techstack-rdap-mcp`, `pdf-to-markdown-tables-mcp`, `ats-hiring-intent-mcp`).

### 1. Claude Code CLI (1-Line Install)

Connect the unified 5-server suite:

```bash
claude mcp add --transport http everlasting-data-suite \
  "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp" \
  --header "Authorization: Bearer YOUR_APIFY_API_TOKEN"
```

Or connect any single low-latency Standby server directly:

```bash
claude mcp add --transport http domain-techstack-rdap \
  https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp \
  --header "Authorization: Bearer YOUR_APIFY_API_TOKEN"
```

### 2. Claude Desktop (`claude_desktop_config.json`)

Use Claude Desktop's **Settings → Connectors → Add custom connector** (Remote MCP URL + Bearer token or Apify OAuth), or bridge via `mcp-remote` in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "everlasting-data-suite": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp",
        "--header",
        "Authorization: Bearer ${APIFY_API_TOKEN}"
      ],
      "env": {
        "APIFY_API_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### 3. Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "everlasting-data-suite": {
      "url": "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    },
    "domain-techstack-rdap": {
      "url": "https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### 4. Windsurf (`~/.codeium/windsurf/mcp_config.json`)

```json
{
  "mcpServers": {
    "appstore-reviews-mcp": {
      "serverUrl": "https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    },
    "website-contact-schema-jsonld-mcp": {
      "serverUrl": "https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    },
    "domain-techstack-rdap-mcp": {
      "serverUrl": "https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    },
    "pdf-to-markdown-tables-mcp": {
      "serverUrl": "https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    },
    "ats-hiring-intent-mcp": {
      "serverUrl": "https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

### 5. VS Code Copilot (`.vscode/mcp.json`)

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "apify-token",
      "description": "Apify API Token",
      "password": true
    }
  ],
  "servers": {
    "everlasting-data-suite": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp",
      "headers": {
        "Authorization": "Bearer ${input:apify-token}"
      }
    }
  }
}
```

### 6. n8n (AI Agent MCP Client Tool Node or HTTP Request Node)

- **MCP Client Tool Node:** Set **Endpoint** to `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp` (or the unified `mcp.apify.com` URL), **Server Transport** to `HTTP Streamable`, and **Authentication** to `Header Auth` (`Authorization: Bearer YOUR_APIFY_API_TOKEN`).
- **Direct REST / Batch API (`HTTP Request` Node):** Call either the Standby REST endpoints (`/api/*`) directly or Apify's synchronous dataset runner (`POST https://api.apify.com/v2/acts/everlasting_card~<actor-slug>/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN`).

---

## Server Details & Real Compact JSON Previews

### 1. `appstore-reviews-mcp`
- **Store:** [apify.com/everlasting_card/appstore-reviews-mcp](https://apify.com/everlasting_card/appstore-reviews-mcp) · **Glama:** [Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/appstore-reviews-mcp) · **Registry:** `io.github.everlasting-data-labs/appstore-reviews-mcp`
- **MCP Endpoint:** `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp` · **REST:** `GET /api/search`, `GET /api/reviews`, `POST /api/pain-points`
- **Tools:** `search_mobile_apps`, `get_app_reviews`, `get_google_play_reviews`, `extract_app_pain_points`, `search_ios_apps`

```json
{
  "reportsCount": 1,
  "reports": [
    {
      "appId": "1232780281",
      "appName": "Notion: Notes, Tasks, AI",
      "storeAverageRating": 4.8,
      "regressionReportCount": 9
    }
  ]
}
```

### 2. `website-contact-schema-jsonld-mcp`
- **Store:** [apify.com/everlasting_card/website-contact-schema-jsonld-mcp](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp) · **Glama:** [Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp) · **Registry:** `io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp`
- **MCP Endpoint:** `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp` · **REST:** `GET /api/contacts`, `GET /api/schema`, `POST /api/enrich`
- **Tools:** `extract_website_contacts`, `extract_schema_jsonld`, `batch_enrich_websites`

```json
{
  "domain": "apify.com",
  "organizationName": "Apify",
  "emails": ["support@apify.com"],
  "socialCount": 4
}
```

### 3. `domain-techstack-rdap-mcp`
- **Store:** [apify.com/everlasting_card/domain-techstack-rdap-mcp](https://apify.com/everlasting_card/domain-techstack-rdap-mcp) · **Glama:** [Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/domain-techstack-rdap-mcp) · **Registry:** `io.github.everlasting-data-labs/domain-techstack-rdap-mcp`
- **MCP Endpoint:** `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp` · **REST:** `GET /api/analyze`, `GET /api/rdap`, `POST /api/enrich`
- **Tools:** `analyze_domain_stack`, `lookup_domain_rdap`, `batch_enrich_domains`

```json
{
  "domain": "stripe.com",
  "httpStatus": 200,
  "emailProvider": "Google Workspace",
  "emailSecurityScore": 100,
  "tlsProtocol": "TLSv1.3"
}
```

### 4. `pdf-to-markdown-tables-mcp`
- **Store:** [apify.com/everlasting_card/pdf-to-markdown-tables-mcp](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp) · **Glama:** [Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp) · **Registry:** `io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp`
- **MCP Endpoint:** `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp` · **REST:** `GET /api/convert`, `GET /api/tables`, `POST /api/batch`
- **Tools:** `pdf_url_to_markdown`, `extract_pdf_tables`, `batch_convert_pdfs`

```json
{
  "fileName": "1706.03762.pdf",
  "title": "Attention Is All You Need",
  "pagesProcessed": 6,
  "tableCount": 2,
  "chunkCount": 14
}
```

### 5. `ats-hiring-intent-mcp`
- **Store:** [apify.com/everlasting_card/ats-hiring-intent-mcp](https://apify.com/everlasting_card/ats-hiring-intent-mcp) · **Glama:** [Connector](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/ats-hiring-intent-mcp) · **Registry:** `io.github.everlasting-data-labs/ats-hiring-intent-mcp`
- **MCP Endpoint:** `https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp` · **REST:** `GET /api/jobs`, `POST /api/signals`, `GET /api/detect-ats`, `GET /api/curated`
- **Tools:** `search_ats_jobs`, `get_company_hiring_signals`, `detect_company_ats`, `list_curated_companies`

```json
{
  "boardsChecked": 2,
  "boardsSucceeded": 2,
  "signals": [
    {
      "companyName": "Vercel",
      "hiringVelocityScore": 84,
      "hiringSurge": true,
      "totalOpenRoles": 81
    }
  ]
}
```

---

## Direct `curl` Smoke Test (MCP Streamable HTTP)

```bash
curl -sS -X POST https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp \
  -H "Authorization: Bearer $APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

---

## Ecosystem Integrations & Registry Links

- **Glama Remote Connectors (6/6 Verified):** [apify-intelligence-suite](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/apify-intelligence-suite) · [appstore-reviews-mcp](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/appstore-reviews-mcp) · [website-contact-schema-jsonld-mcp](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp) · [domain-techstack-rdap-mcp](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/domain-techstack-rdap-mcp) · [pdf-to-markdown-tables-mcp](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp) · [ats-hiring-intent-mcp](https://glama.ai/mcp/connectors/io.github.everlasting-data-labs/ats-hiring-intent-mcp)
- **Official MCP Registry (6/6 Active):** [registry.modelcontextprotocol.io/v0.1/servers?search=everlasting-data-labs&version=latest](https://registry.modelcontextprotocol.io/v0.1/servers?search=everlasting-data-labs&version=latest)
- **Postman Public API Network (37 Live Requests + Saved Examples):** [Everlasting Data Labs Public Workspace](https://www.postman.com/everlasting-data-labs/everlasting-data-labs-mcp-pure-http-apis/overview)
- **Apify Publisher Hub:** [apify.com/everlasting_card](https://apify.com/everlasting_card)
- **Dify Plugin Marketplace (LIVE):** [marketplace.dify.ai/plugins/everlasting-data-labs/everlasting_data_mcp_suite](https://marketplace.dify.ai/plugins/everlasting-data-labs/everlasting_data_mcp_suite) ([Plugin Source](https://github.com/everlasting-data-labs/everlasting-data-dify-plugin))
- **mcpservers.org Directory (5/5 Verified Live):** [domain-techstack-rdap-mcp](https://mcpservers.org/servers/apify-com-everlastingcard-domain-techstack-rdap-mcp) · [appstore-reviews-mcp](https://mcpservers.org/servers/apify-com-everlastingcard-appstore-reviews-mcp) · [website-contact-schema-jsonld-mcp](https://mcpservers.org/servers/apify-com-everlastingcard-website-contact-schema-jsonld-mcp) · [pdf-to-markdown-tables-mcp](https://mcpservers.org/servers/apify-com-everlastingcard-pdf-to-markdown-tables-mcp) · [ats-hiring-intent-mcp](https://mcpservers.org/servers/apify-com-everlastingcard-ats-hiring-intent-mcp)
- **TensorBlock MCP Index (LIVE):** [tensorblock.co/mcp/servers/github-everlasting-data-labs-apify-mcp-servers-5b14dbc1](https://tensorblock.co/mcp/servers/github-everlasting-data-labs-apify-mcp-servers-5b14dbc1)
- **Manifest Source:** All 6 validated Official MCP Registry `v1.1.0` `server.json` files live under [`servers/`](./servers/) and are published via [GitHub Actions OIDC](./.github/workflows/publish-mcp.yml).

## License

MIT — see [LICENSE](./LICENSE).
