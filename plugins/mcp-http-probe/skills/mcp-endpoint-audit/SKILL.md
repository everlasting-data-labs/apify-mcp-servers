---
name: mcp-endpoint-audit
description: Probe remote or local MCP Streamable HTTP (/mcp) endpoints, lint Draft 2020-12 tool JSON Schemas, measure initialize/tools-list latency, emit SARIF 2.1.0, and export mcp.json using mcp-http-probe.
allowed-tools: Bash, Read, Grep, Glob
---

# MCP Streamable HTTP Endpoint Probe & Schema Linter (`mcp-http-probe`)

Use the MIT-licensed, zero-dependency Python 3.10+ CLI `mcp-http-probe` ([`everlasting-data-labs/mcp-http-probe`](https://github.com/everlasting-data-labs/mcp-http-probe), PyPI: `mcp-http-probe`) to test Model Context Protocol Streamable HTTP (`/mcp`) servers end-to-end: JSON-RPC 2.0 `initialize` + `tools/list`, SSE vs JSON transport handling, `Mcp-Session-Id` propagation, Draft 2020-12 tool schema linting, latency telemetry, and SARIF 2.1.0 output.

## Prerequisite Check

```bash
command -v mcp-http-probe >/dev/null 2>&1 || pip install mcp-http-probe
```

## Core Commands

### 1. Probe a Public Streamable HTTP MCP Endpoint

```bash
mcp-http-probe https://gitmcp.io/modelcontextprotocol/servers --json
```

### 2. Probe an Authenticated Endpoint (Safe Env-Var Token Passing)

Never pass secret tokens inline as CLI flags; always reference an environment variable name with `--token-env`:

```bash
mcp-http-probe https://everlasting-card--domain-techstack-rdap-mcp.apify.actor/mcp \
  --token-env APIFY_API_TOKEN \
  --json
```

### 3. Audit a Local Development MCP Server & Emit SARIF 2.1.0

`mcp-http-probe` is SSRF-safe by default (blocks loopback/RFC1918/metadata IPs); pass `--allow-private` strictly for local dev testing:

```bash
mcp-http-probe http://127.0.0.1:8080/mcp \
  --allow-private \
  --strict \
  --sarif-out mcp-lint.sarif \
  --json-out mcp-report.json \
  --summary-out mcp-summary.md
```

### 4. Generate Client `mcp.json` Snippets

```bash
mcp-http-probe https://your-server.example/mcp --export-config claude
mcp-http-probe https://your-server.example/mcp --export-config cursor
```

## Exit Code Interpretation

- `0`: Handshake succeeded and zero schema errors (or endpoint cleanly returned `401`/`403` auth-required).
- `1`: SSRF blocked, transport error, `initialize` failed, or >=1 schema error (invalid tool names `^[a-zA-Z0-9._-]{1,64}$`, duplicate names, non-`object` `inputSchema`, missing `required` properties).
- `2`: Invalid CLI arguments, or `--strict` enabled with >=1 schema warning (e.g., short `<10`-char tool description or undocumented properties).
