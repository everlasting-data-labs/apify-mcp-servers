# Apify Pure-HTTP MCP Suite — Python Cookbook & Agent Recipes

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)

Zero-dependency **Python SDK, CLI, MCP client configs (Claude Desktop, Cursor, Apify Hosted MCP), and LangChain / LangGraph recipes** covering all 4 live Pure-HTTP Standby MCP Suite Actors by **Everlasting Data Labs**:

| Actor | Standby `/mcp` Endpoint | Dedicated Docs | Apify Store |
| :--- | :--- | :--- | :--- |
| **1. App Store & Google Play Reviews MCP** | `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp` | [Docs & Configs](https://everlasting-data-labs.github.io/apify-mcp-servers/appstore-reviews-mcp/) | [Store](https://apify.com/everlasting_card/appstore-reviews-mcp) |
| **2. Website Contact & Schema.org JSON-LD MCP** | `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp` | [Docs & Configs](https://everlasting-data-labs.github.io/apify-mcp-servers/website-contact-schema-jsonld-mcp/) | [Store](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp) |
| **3. Domain Tech-Stack, RDAP, DNS & SSL MCP** | `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp` | [Docs & Configs](https://everlasting-data-labs.github.io/apify-mcp-servers/domain-techstack-rdap-mcp/) | [Store](https://apify.com/everlasting_card/domain-techstack-rdap-mcp) |
| **4. PDF to LLM Markdown, Tables & RAG Chunks MCP** | `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp` | [Docs & Configs](https://everlasting-data-labs.github.io/apify-mcp-servers/pdf-to-markdown-tables-mcp/) | [Store](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp) |

> **Free Apify account includes $5/mo credits (no credit card required, ~1,500–5,000+ calls).** All 4 Actors run on pure HTTP / native Node sockets at `256 MB` RAM with zero proxy surcharges and `readOnlyHint: true` MCP tool annotations.

---

## Quickstart (Zero-Dependency Python CLI)

No external packages are required for the core SDK or CLI (Python 3.9+ stdlib only):

```bash
export APIFY_TOKEN="apify_api_YOUR_TOKEN"

# 1. Google Play + Apple App Store 1-star bug & churn reviews → CSV
python3 -m apify_mcp_suite --format csv appstore-reviews \
  --apps com.openai.chatgpt 1232780281 --countries us gb --max-rating 2

# 2. Cross-store pain-point & versionRegressionAlert report
python3 -m apify_mcp_suite appstore-pain-points --apps com.openai.chatgpt notion.id --countries us gb

# 3. B2B website contact, Cloudflare email decoder & /llms.txt enrichment → CRM CSV
python3 -m apify_mcp_suite --format csv website-contacts --urls stripe.com apify.com linear.app

# 4. Bulk domain tech-stack (252 rules), IANA RDAP, DMARC/SPF & TLS audit → CSV
python3 -m apify_mcp_suite --format csv domain-enrich --domains shopify.com stripe.com linear.app

# 5. Convert public PDF URL into 2-column Markdown, tables & 512-token RAG chunks
python3 -m apify_mcp_suite pdf-convert --url https://arxiv.org/pdf/1706.03762 --max-pages 6

# 6. Inspect live read-only MCP tools over Streamable HTTP JSON-RPC 2.0
python3 -m apify_mcp_suite mcp-tools --service domain
```

---

## Included Runnable Recipes

| Recipe | Target Actor(s) | Path |
| :--- | :--- | :--- |
| **App Store & Google Play Regression Monitor** | `appstore-reviews-mcp` | [`recipes/appstore_regression_monitor.py`](recipes/appstore_regression_monitor.py) |
| **B2B Website Contact & JSON-LD Enricher** | `website-contact-schema-jsonld-mcp` | [`recipes/website_b2b_contact_enricher.py`](recipes/website_b2b_contact_enricher.py) |
| **Domain Tech-Stack, RDAP & DMARC Auditor** | `domain-techstack-rdap-mcp` | [`recipes/domain_techstack_security_audit.py`](recipes/domain_techstack_security_audit.py) |
| **PDF-to-Markdown, Tables & RAG Pipeline** | `pdf-to-markdown-tables-mcp` | [`recipes/pdf_rag_table_pipeline.py`](recipes/pdf_rag_table_pipeline.py) |
| **LangChain / LangGraph Multi-Server Agent** | All 4 Suite Actors | [`recipes/langchain_suite_agent.py`](recipes/langchain_suite_agent.py) |
| **Claude Desktop Config** | All 4 Suite Actors | [`recipes/mcp-clients/claude-desktop-suite.json`](recipes/mcp-clients/claude-desktop-suite.json) |
| **Cursor MCP Config** | All 4 Suite Actors | [`recipes/mcp-clients/cursor-suite.json`](recipes/mcp-clients/cursor-suite.json) |
| **Apify Hosted Unified MCP Config** | All 4 Suite Actors | [`recipes/mcp-clients/apify-hosted-suite.json`](recipes/mcp-clients/apify-hosted-suite.json) |

---

## Running Offline Unit Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — Copyright (c) 2026–2027 Everlasting Data Labs.
