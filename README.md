# Everlasting Data Labs — Live Pure-HTTP & Streamable HTTP MCP Servers

Five production, zero-proxy **Model Context Protocol (MCP) Streamable HTTP (`/mcp`)** & REST intelligence servers hosted on Apify ([`everlasting_card`](https://apify.com/everlasting_card)).

## Live MCP Servers

| Registry ID | Live Streamable HTTP Endpoint | Tools | Apify Store |
| :--- | :--- | :--- | :--- |
| `io.github.everlasting-data-labs/appstore-reviews-mcp` | `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp` | `search_ios_apps`, `get_app_reviews`, `extract_app_pain_points` | [Store Page](https://apify.com/everlasting_card/appstore-reviews-mcp) |
| `io.github.everlasting-data-labs/website-contact-schema-jsonld-mcp` | `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp` | `extract_website_contacts`, `extract_schema_jsonld`, `batch_enrich_websites` | [Store Page](https://apify.com/everlasting_card/website-contact-schema-jsonld-mcp) |
| `io.github.everlasting-data-labs/domain-techstack-rdap-mcp` | `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp` | `analyze_domain_stack`, `lookup_domain_rdap`, `batch_enrich_domains` | [Store Page](https://apify.com/everlasting_card/domain-techstack-rdap-mcp) |
| `io.github.everlasting-data-labs/pdf-to-markdown-tables-mcp` | `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp` | `pdf_url_to_markdown`, `extract_pdf_tables`, `batch_convert_pdfs` | [Store Page](https://apify.com/everlasting_card/pdf-to-markdown-tables-mcp) |
| `io.github.everlasting-data-labs/ats-hiring-intent-mcp` | `https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp` | `search_ats_jobs`, `get_company_hiring_signals`, `detect_company_ats`, `list_curated_companies` | [Store Page](https://apify.com/everlasting_card/ats-hiring-intent-mcp) |
| `io.github.everlasting-data-labs/apify-intelligence-suite` | `https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,...` | All 5 live servers in one unified MCP endpoint | [Publisher Hub](https://apify.com/everlasting_card) |

## 30-Second Quickstart (Claude, Cursor, Windsurf, Dify, n8n)

Get an Apify API token from [Apify Console → Settings → API & Integrations](https://console.apify.com/settings/integrations) (or buy a prepaid x402/MPP/Skyfire token with USDC at [https://agi.apify.com](https://agi.apify.com)).

```json
{
  "mcpServers": {
    "appstore-reviews": {
      "type": "streamable-http",
      "url": "https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    },
    "website-contact-schema": {
      "type": "streamable-http",
      "url": "https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp",
      "headers": { "Authorization": "Bearer YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

## Ecosystem Integrations

- **Postman Public API Network (37 Ready-to-Run REST & MCP Requests):** [Everlasting Data Labs Public Workspace](https://www.postman.com/everlasting-data-labs/everlasting-data-labs-mcp-pure-http-apis/overview)
- **Dify Tool Plugin Source:** [everlasting-data-labs/everlasting-data-dify-plugin](https://github.com/everlasting-data-labs/everlasting-data-dify-plugin)
