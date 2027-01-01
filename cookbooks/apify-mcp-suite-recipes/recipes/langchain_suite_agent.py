"""
Recipe 5: LangChain / LangGraph Multi-Server MCP Adapter & StructuredTool Suite.

Connects all 4 Pure-HTTP MCP Suite Actors over native Streamable HTTP MCP:
  - appstore-reviews-mcp
  - website-contact-schema-jsonld-mcp
  - domain-techstack-rdap-mcp
  - pdf-to-markdown-tables-mcp

Usage:
  export APIFY_TOKEN="apify_api_YOUR_TOKEN"
  pip install langchain-mcp-adapters langchain-core
  python3 recipes/langchain_suite_agent.py
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apify_mcp_suite import STANDBY_URLS, ApifyMcpSuiteClient


def build_mcp_suite_config(apify_token: Optional[str] = None) -> dict:
    """Build a MultiServerMCPClient config dictionary spanning all 4 Suite Actors."""
    token = (apify_token or os.environ.get("APIFY_TOKEN") or "").strip()
    if not token:
        raise ValueError("Set APIFY_TOKEN before connecting to the Apify MCP Suite.")
    headers = {"Authorization": f"Bearer {token}"}
    return {
        name: {
            "transport": "streamable_http",
            "url": f"{base_url}/mcp",
            "headers": headers,
        }
        for name, base_url in STANDBY_URLS.items()
    }


def build_langchain_tools(apify_token: Optional[str] = None):
    """Wrap the 4 Pure-HTTP Suite Actors as LangChain StructuredTool instances."""
    from langchain_core.tools import StructuredTool

    client = ApifyMcpSuiteClient(apify_token=apify_token)

    def get_app_pain_points(apps: List[str], countries: Optional[List[str]] = None) -> str:
        return json.dumps(
            client.extract_app_pain_points(apps=apps, countries=countries or ["us", "gb"]),
            indent=2,
        )

    def enrich_websites(urls: List[str], max_subpages: int = 2) -> str:
        return json.dumps(client.batch_enrich_websites(urls=urls, max_subpages=max_subpages), indent=2)

    def enrich_domains(domains: List[str]) -> str:
        return json.dumps(client.batch_enrich_domains(domains=domains), indent=2)

    def convert_pdf(url: str, max_pages: int = 10) -> str:
        return json.dumps(client.convert_pdf_url(url=url, max_pages=max_pages), indent=2)

    return [
        StructuredTool.from_function(
            func=get_app_pain_points,
            name="extract_app_pain_points",
            description="Analyze Google Play & Apple App Store reviews for 5-star histograms, pain points, and version regression alerts.",
        ),
        StructuredTool.from_function(
            func=enrich_websites,
            name="batch_enrich_websites",
            description="Extract public business emails (including Cloudflare-decoded addresses), socials, /llms.txt, and Schema.org JSON-LD.",
        ),
        StructuredTool.from_function(
            func=enrich_domains,
            name="batch_enrich_domains",
            description="Profile domains across 252 tech-stack rules, IANA RDAP, DNS SPF/DMARC grades, TLS certs, and AI-crawler policies.",
        ),
        StructuredTool.from_function(
            func=convert_pdf,
            name="pdf_url_to_markdown",
            description="Convert a public PDF URL into 2-column de-interleaved LLM Markdown, structured tables, citations, and 512-token RAG chunks.",
        ),
    ]


async def load_mcp_tools_async(apify_token: Optional[str] = None):
    """Connect directly via langchain-mcp-adapters Streamable HTTP transport."""
    from langchain_mcp_adapters.client import MultiServerMCPClient

    mcp_client = MultiServerMCPClient(build_mcp_suite_config(apify_token))
    return await mcp_client.get_tools()


if __name__ == "__main__":
    loaded = asyncio.run(load_mcp_tools_async())
    print("Loaded MCP tools across 4 Suite Actors:", [t.name for t in loaded])
