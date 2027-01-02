# 1-Click Zero-Token MCP Install Guide (`llms-install.md`)

This guide lets Cline, Cursor, VS Code Copilot, Claude Code, Claude Desktop, or any MCP-compatible coding agent connect to the **Everlasting Data Labs Live Pure-HTTP MCP Suite** over **Streamable HTTP** with zero local builds, zero Node/Python installs, and **zero manual API-token copy-paste** via **RFC 7591 OAuth 2.1**.

## Recommended: Zero-Token OAuth 2.1 (No API Key Needed)

Apify's hosted MCP gateway (`https://mcp.apify.com`) implements full RFC 7591 OAuth 2.1 Dynamic Client Registration + PKCE (`S256`). When an MCP client connects without an `Authorization` header, the browser opens Apify sign-in (Google, GitHub, or email) and automatically unlocks Apify's **`$5/mo` free developer credits (no credit card required, ~1,500–5,000+ calls/mo)**.

### Step 1: Add the Unified 5-Server Endpoint (18 Read-Only Tools)

Add this zero-token Streamable HTTP entry to `cline_mcp_settings.json` (or `.cursor/mcp.json` / `.vscode/mcp.json` / Claude Desktop Connectors):

```json
{
  "mcpServers": {
    "everlasting-data-suite": {
      "url": "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp",
      "type": "streamableHttp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Optional: Connect a Single Server (Smaller Tool Context, Still Zero-Token OAuth 2.1)

Replace `url` above with any single server URL:

- `https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp`
- `https://mcp.apify.com/?tools=everlasting_card/website-contact-schema-jsonld-mcp`
- `https://mcp.apify.com/?tools=everlasting_card/domain-techstack-rdap-mcp`
- `https://mcp.apify.com/?tools=everlasting_card/pdf-to-markdown-tables-mcp`
- `https://mcp.apify.com/?tools=everlasting_card/ats-hiring-intent-mcp`

Or install directly via Claude Code CLI (zero flags/headers):

```bash
claude mcp add --transport http everlasting-data-suite \
  "https://mcp.apify.com/?tools=everlasting_card/appstore-reviews-mcp,everlasting_card/website-contact-schema-jsonld-mcp,everlasting_card/domain-techstack-rdap-mcp,everlasting_card/pdf-to-markdown-tables-mcp,everlasting_card/ats-hiring-intent-mcp"
```

## Step 2: Verify Connection

Complete the one-time browser OAuth sign-in if prompted, confirm the client discovers the read-only tools (`tools/list`), and run a quick smoke call such as `analyze_domain_stack` on `stripe.com` or `list_curated_companies` on `ats-hiring-intent-mcp`.

---

## Fallback: Headless / CI / Autonomous Bearer Token Mode

If running in a headless environment without browser OAuth (CI pipelines, backend agents, or x402/MPP USDC agents using prepaid tokens from `https://agi.apify.com`), pass `Authorization: Bearer <USER_APIFY_API_TOKEN>` (free token at `https://console.apify.com/settings/integrations`) to either the `mcp.apify.com` URL above or any direct Standby `/mcp` endpoint:

- `https://everlasting-card--appstore-reviews-mcp.apify.actor/mcp`
- `https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor/mcp`
- `https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp`
- `https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor/mcp`
- `https://everlasting-card--ats-hiring-intent-mcp.apify.actor/mcp`
