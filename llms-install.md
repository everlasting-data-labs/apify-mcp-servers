# Cline 1-Click Install Guide (`llms-install.md`)

This guide lets Cline (or any autonomous coding agent) configure the **Everlasting Data Labs Live Pure-HTTP MCP Suite** over **Streamable HTTP** with zero local builds, zero Node/Python dependency installs, and zero headless browsers.

## Prerequisites

Ask the user for their **Apify API Token** (`APIFY_API_TOKEN`):
- Developers can copy a free token (`$5/mo` included credits) from `https://console.apify.com/settings/integrations`.
- Autonomous agents can buy prepaid x402/MPP tokens with USDC at `https://agi.apify.com`.

## Step 1: Add to Cline's MCP Settings (`cline_mcp_settings.json`)

Add the unified 5-server remote Streamable HTTP MCP endpoint (16 tools covering dual Apple App Store & Google Play reviews, depth-1 Website Contacts & Schema.org JSON-LD, 252-tech Domain RDAP/DNS/SSL/AI-crawler readiness, 2-column PDF-to-Markdown/Tables/RAG chunks, and 6-engine ATS hiring intent) to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "everlasting-data-suite": {
      "url": "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp",
      "type": "streamableHttp",
      "headers": {
        "Authorization": "Bearer <USER_APIFY_API_TOKEN>"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Optional: Add Individual Standby `/mcp` Endpoints Directly

If the user only wants a specific server for minimal tool context size, use any of these direct Streamable HTTP URLs with the same `"type": "streamableHttp"` and `Authorization: Bearer <USER_APIFY_API_TOKEN>` header:

- `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp`
- `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp`
- `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp`
- `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp`
- `https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp`

## Step 2: Verify Connection

Confirm Cline discovers the server tools (`tools/list`), or run a quick read-only test call such as `analyze_domain_stack` on `stripe.com` or `list_curated_companies` on `ats-hiring-intent-mcp`.
