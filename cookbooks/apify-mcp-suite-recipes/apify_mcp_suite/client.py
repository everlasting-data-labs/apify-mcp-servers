"""
Zero-dependency Python client covering all 4 Pure-HTTP Apify Standby & MCP Suite Actors
by Everlasting Data Labs:
  1. appstore-reviews-mcp
  2. website-contact-schema-jsonld-mcp
  3. domain-techstack-rdap-mcp
  4. pdf-to-markdown-tables-mcp

Supports:
  - Standby low-latency REST endpoints (/api/*)
  - Standby Streamable HTTP MCP JSON-RPC 2.0 (/mcp)
  - Apify Synchronous Batch Runs (/v2/acts/everlasting_card~<slug>/run-sync-get-dataset-items)
"""

from __future__ import annotations

import csv
import io
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Sequence

APIFY_API_BASE = "https://api.apify.com/v2"

ACTOR_SLUGS: Dict[str, str] = {
    "appstore": "everlasting_card~appstore-reviews-mcp",
    "website": "everlasting_card~website-contact-schema-jsonld-mcp",
    "domain": "everlasting_card~domain-techstack-rdap-mcp",
    "pdf": "everlasting_card~pdf-to-markdown-tables-mcp",
}

STANDBY_URLS: Dict[str, str] = {
    "appstore": "https://everlasting-card--appstore-reviews-mcp.apify.actor",
    "website": "https://everlasting-card--website-contact-schema-jsonld-mcp.apify.actor",
    "domain": "https://everlasting-card--domain-techstack-rdap-mcp.apify.actor",
    "pdf": "https://everlasting-card--pdf-to-markdown-tables-mcp.apify.actor",
}

HOSTED_MCP_SUITE_URL = (
    "https://mcp.apify.com/?tools="
    "everlasting_card/appstore-reviews-mcp,"
    "everlasting_card/website-contact-schema-jsonld-mcp,"
    "everlasting_card/domain-techstack-rdap-mcp,"
    "everlasting_card/pdf-to-markdown-tables-mcp"
)

REVIEW_CSV_COLUMNS = [
    "store",
    "appId",
    "appName",
    "country",
    "rating",
    "appVersion",
    "sentiment",
    "urgencyScore",
    "isChurnRisk",
    "isRegressionReport",
    "isFeatureRequest",
    "painPointCategories",
    "title",
    "body",
    "postedAt",
]

CONTACT_CSV_COLUMNS = [
    "domain",
    "organizationName",
    "primaryEmail",
    "personalWorkEmails",
    "roleInboxEmails",
    "cfDecodedEmailsCount",
    "primaryPhone",
    "linkedinUrl",
    "xUrl",
    "githubUrl",
    "hasLlmsTxt",
    "schemaTypes",
]

DOMAIN_CSV_COLUMNS = [
    "domain",
    "httpStatus",
    "primaryCms",
    "primaryHostingCdn",
    "isShopify",
    "isWordPress",
    "isCloudflare",
    "emailProvider",
    "dnsProvider",
    "emailAuthGrade",
    "httpSecurityHeadersGrade",
    "hasLlmsTxt",
    "registrar",
    "domainAgeYears",
    "daysUntilDomainExpiry",
    "tlsProtocol",
    "sslDaysRemaining",
    "technologies",
]


class SuiteApiError(RuntimeError):
    """Raised when an Apify Standby, MCP, or Batch API request fails."""

    def __init__(self, message: str, status_code: Optional[int] = None, body: Optional[str] = None) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.body = body


class ApifyMcpSuiteClient:
    """Stdlib-only Python client for the 4 Pure-HTTP MCP Suite Actors on Apify."""

    def __init__(
        self,
        apify_token: Optional[str] = None,
        *,
        standby_urls: Optional[Dict[str, str]] = None,
        apify_api_base: str = APIFY_API_BASE,
        timeout: int = 60,
        user_agent: str = "apify-mcp-suite-recipes/1.0.0",
    ) -> None:
        token = (apify_token or os.environ.get("APIFY_TOKEN") or "").strip()
        if not token:
            raise ValueError(
                "Missing Apify API token. Pass apify_token=... or set APIFY_TOKEN in your environment."
            )
        self.apify_token = token
        merged = dict(STANDBY_URLS)
        if standby_urls:
            merged.update({k: v.rstrip("/") for k, v in standby_urls.items()})
        self.standby_urls = merged
        self.apify_api_base = apify_api_base.rstrip("/")
        self.timeout = timeout
        self.user_agent = user_agent

    def _standby_base(self, service: str) -> str:
        if service not in self.standby_urls:
            raise ValueError(f"Unknown service '{service}'. Expected one of: {', '.join(sorted(self.standby_urls))}")
        return self.standby_urls[service]

    def _request_json(
        self,
        method: str,
        url: str,
        *,
        payload: Optional[Dict[str, Any]] = None,
        extra_headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        headers = {
            "User-Agent": self.user_agent,
            "Accept": "application/json",
            "Authorization": f"Bearer {self.apify_token}",
        }
        if extra_headers:
            headers.update(extra_headers)

        data: Optional[bytes] = None
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"

        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw.strip() else {}
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            raise SuiteApiError(
                f"HTTP {exc.code} calling {method.upper()} {url}: {err_body[:300]}",
                status_code=exc.code,
                body=err_body,
            ) from exc
        except urllib.error.URLError as exc:
            raise SuiteApiError(f"Network error calling {url}: {exc.reason}") from exc

    # ------------------------------------------------------------------
    # 1. App Store & Google Play Reviews MCP (appstore)
    # ------------------------------------------------------------------

    def search_mobile_apps(
        self,
        term: str,
        *,
        store: str = "both",
        country: str = "us",
        limit: int = 10,
    ) -> Dict[str, Any]:
        """Search Apple App Store and/or Google Play Store for app IDs and metadata."""
        qs = urllib.parse.urlencode(
            {"term": term.strip(), "store": store, "country": country, "limit": str(limit)}
        )
        return self._request_json("GET", f"{self._standby_base('appstore')}/api/search?{qs}")

    def get_app_reviews(
        self,
        apps: Sequence[str],
        *,
        store: str = "auto",
        countries: Sequence[str] = ("us",),
        sort_by: str = "mostRecent",
        min_rating: int = 1,
        max_rating: int = 5,
        keyword: Optional[str] = None,
        max_reviews: int = 30,
    ) -> Dict[str, Any]:
        """Fetch deduplicated Apple App Store & Google Play reviews over Standby REST."""
        cleaned = [a.strip() for a in apps if a.strip()]
        if not cleaned:
            raise ValueError("apps must contain at least one Google Play package ID or Apple App ID.")
        params: Dict[str, str] = {
            "apps": ",".join(cleaned),
            "store": store,
            "countries": ",".join(c.strip() for c in countries if c.strip()),
            "sortBy": sort_by,
            "minRating": str(min_rating),
            "maxRating": str(max_rating),
            "maxReviews": str(max_reviews),
        }
        if keyword:
            params["keyword"] = keyword
        qs = urllib.parse.urlencode(params)
        return self._request_json("GET", f"{self._standby_base('appstore')}/api/reviews?{qs}")

    def extract_app_pain_points(
        self,
        apps: Sequence[str],
        *,
        store: str = "auto",
        countries: Sequence[str] = ("us", "gb"),
        sample_size: int = 60,
        sort_by: str = "mostRecent",
        include_histogram: bool = True,
    ) -> Dict[str, Any]:
        """Generate cross-store pain-point & versionRegressionAlert teardowns."""
        cleaned = [a.strip() for a in apps if a.strip()]
        if not cleaned:
            raise ValueError("apps must contain at least one target app.")
        qs = urllib.parse.urlencode(
            {
                "apps": ",".join(cleaned),
                "store": store,
                "countries": ",".join(c.strip() for c in countries if c.strip()),
                "sampleSize": str(sample_size),
                "sortBy": sort_by,
                "includeHistogram": "true" if include_histogram else "false",
            }
        )
        return self._request_json("GET", f"{self._standby_base('appstore')}/api/pain-points?{qs}")

    # ------------------------------------------------------------------
    # 2. Website Contacts & Schema.org JSON-LD MCP (website)
    # ------------------------------------------------------------------

    def extract_website_contacts(self, url: str, *, max_subpages: int = 2) -> Dict[str, Any]:
        """Extract public contacts, Cloudflare-decoded emails, socials & /llms.txt for 1 site."""
        qs = urllib.parse.urlencode({"url": url.strip(), "maxSubpages": str(max_subpages)})
        return self._request_json("GET", f"{self._standby_base('website')}/api/contacts?{qs}")

    def extract_website_schema(self, url: str) -> Dict[str, Any]:
        """Extract flattened Schema.org JSON-LD entities & OpenGraph tags from 1 URL."""
        qs = urllib.parse.urlencode({"url": url.strip()})
        return self._request_json("GET", f"{self._standby_base('website')}/api/schema?{qs}")

    def batch_enrich_websites(self, urls: Sequence[str], *, max_subpages: int = 2) -> Dict[str, Any]:
        """Concurrently enrich up to 20 business domains over Standby REST."""
        cleaned = [u.strip() for u in urls if u.strip()]
        if not cleaned:
            raise ValueError("urls must contain at least one website domain or URL.")
        qs = urllib.parse.urlencode({"urls": ",".join(cleaned[:20]), "maxSubpages": str(max_subpages)})
        return self._request_json("GET", f"{self._standby_base('website')}/api/enrich?{qs}")

    # ------------------------------------------------------------------
    # 3. Domain Tech-Stack, RDAP, DNS & SSL MCP (domain)
    # ------------------------------------------------------------------

    def analyze_domain_stack(
        self,
        domain: str,
        *,
        include_rdap: bool = True,
        include_dns: bool = True,
        include_tls: bool = True,
        include_http_tech_stack: bool = True,
        include_ai_readiness: bool = True,
    ) -> Dict[str, Any]:
        """Run a full 5-layer tech-stack, RDAP, DNS, TLS & AI-readiness audit on 1 domain."""
        qs = urllib.parse.urlencode(
            {
                "domain": domain.strip(),
                "includeRdap": str(include_rdap).lower(),
                "includeDns": str(include_dns).lower(),
                "includeTls": str(include_tls).lower(),
                "includeHttpTechStack": str(include_http_tech_stack).lower(),
                "includeAiReadiness": str(include_ai_readiness).lower(),
            }
        )
        return self._request_json("GET", f"{self._standby_base('domain')}/api/analyze?{qs}")

    def lookup_domain_rdap(self, domains: Sequence[str], *, include_dns: bool = True) -> Dict[str, Any]:
        """Perform authoritative IANA RDAP + optional DNS lookups for up to 20 domains."""
        cleaned = [d.strip() for d in domains if d.strip()]
        if not cleaned:
            raise ValueError("domains must contain at least one domain.")
        qs = urllib.parse.urlencode(
            {"domains": ",".join(cleaned[:20]), "includeDns": str(include_dns).lower()}
        )
        return self._request_json("GET", f"{self._standby_base('domain')}/api/rdap?{qs}")

    def batch_enrich_domains(
        self,
        domains: Sequence[str],
        *,
        include_rdap: bool = True,
        include_dns: bool = True,
        include_tls: bool = True,
        include_http_tech_stack: bool = True,
        include_ai_readiness: bool = True,
    ) -> Dict[str, Any]:
        """Concurrently enrich up to 25 domains with tech-stack, RDAP, DNS & security grades."""
        cleaned = [d.strip() for d in domains if d.strip()]
        if not cleaned:
            raise ValueError("domains must contain at least one domain.")
        qs = urllib.parse.urlencode(
            {
                "domains": ",".join(cleaned[:25]),
                "includeRdap": str(include_rdap).lower(),
                "includeDns": str(include_dns).lower(),
                "includeTls": str(include_tls).lower(),
                "includeHttpTechStack": str(include_http_tech_stack).lower(),
                "includeAiReadiness": str(include_ai_readiness).lower(),
            }
        )
        return self._request_json("GET", f"{self._standby_base('domain')}/api/enrich?{qs}")

    # ------------------------------------------------------------------
    # 4. PDF to LLM Markdown, Tables & RAG Chunks MCP (pdf)
    # ------------------------------------------------------------------

    def convert_pdf_url(
        self,
        url: str,
        *,
        max_pages: int = 25,
        extract_tables: bool = True,
        generate_chunks: bool = True,
        chunk_size_tokens: int = 512,
        chunk_overlap_tokens: int = 64,
    ) -> Dict[str, Any]:
        """Convert 1 public PDF URL to layout-aware Markdown, tables & RAG chunks."""
        qs = urllib.parse.urlencode(
            {
                "url": url.strip(),
                "maxPages": str(max_pages),
                "extractTables": str(extract_tables).lower(),
                "generateChunks": str(generate_chunks).lower(),
                "chunkSizeTokens": str(chunk_size_tokens),
                "chunkOverlapTokens": str(chunk_overlap_tokens),
            }
        )
        return self._request_json("GET", f"{self._standby_base('pdf')}/api/convert?{qs}")

    def extract_pdf_tables(self, url: str, *, max_pages: int = 30) -> Dict[str, Any]:
        """Extract structured Markdown, JSON & CSV tables from 1 public PDF URL."""
        qs = urllib.parse.urlencode({"url": url.strip(), "maxPages": str(max_pages)})
        return self._request_json("GET", f"{self._standby_base('pdf')}/api/tables?{qs}")

    def batch_convert_pdfs(
        self,
        urls: Sequence[str],
        *,
        max_pages_per_pdf: int = 15,
        extract_tables: bool = True,
        generate_chunks: bool = True,
        chunk_size_tokens: int = 512,
        chunk_overlap_tokens: int = 64,
    ) -> Dict[str, Any]:
        """Concurrently convert up to 10 public PDF URLs via POST /api/batch."""
        cleaned = [u.strip() for u in urls if u.strip()]
        if not cleaned:
            raise ValueError("urls must contain at least one public PDF URL.")
        return self._request_json(
            "POST",
            f"{self._standby_base('pdf')}/api/batch",
            payload={
                "urls": cleaned[:10],
                "maxPagesPerPdf": max_pages_per_pdf,
                "extractTables": extract_tables,
                "generateChunks": generate_chunks,
                "chunkSizeTokens": chunk_size_tokens,
                "chunkOverlapTokens": chunk_overlap_tokens,
            },
        )

    # ------------------------------------------------------------------
    # 5. Streamable HTTP MCP JSON-RPC 2.0 & Apify Batch Sync Helpers
    # ------------------------------------------------------------------

    def mcp_rpc(
        self,
        service: str,
        method: str,
        params: Optional[Dict[str, Any]] = None,
        request_id: int = 1,
    ) -> Dict[str, Any]:
        """Send a stateless JSON-RPC 2.0 request to any Suite Actor's /mcp endpoint."""
        body: Dict[str, Any] = {"jsonrpc": "2.0", "id": request_id, "method": method}
        if params is not None:
            body["params"] = params
        resp = self._request_json(
            "POST",
            f"{self._standby_base(service)}/mcp",
            payload=body,
            extra_headers={"Accept": "application/json, text/event-stream"},
        )
        if isinstance(resp, dict) and "error" in resp:
            raise SuiteApiError(f"MCP error on {service}/{method}: {resp['error']}")
        return resp

    def mcp_list_tools(self, service: str) -> List[Dict[str, Any]]:
        """List read-only annotated MCP tools exposed by a Suite Actor."""
        resp = self.mcp_rpc(service, "tools/list", {})
        return list(resp.get("result", {}).get("tools", []))

    def mcp_call_tool(self, service: str, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Invoke a named MCP tool on a Suite Actor and decode its JSON text output."""
        resp = self.mcp_rpc(service, "tools/call", {"name": tool_name, "arguments": arguments})
        result = resp.get("result", {})
        content = result.get("content", [])
        if content and isinstance(content[0], dict) and "text" in content[0]:
            text = content[0]["text"]
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return {"rawText": text}
        return result

    def run_batch_sync(
        self,
        service: str,
        actor_input: Dict[str, Any],
        *,
        memory_mbytes: int = 256,
        timeout_secs: int = 120,
        max_total_charge_usd: Optional[float] = None,
    ) -> List[Dict[str, Any]]:
        """Run any of the 4 Suite Actors synchronously using Apify's tilde '~' identifier syntax."""
        if service not in ACTOR_SLUGS:
            raise ValueError(f"Unknown service '{service}'. Expected one of: {', '.join(sorted(ACTOR_SLUGS))}")
        params: Dict[str, str] = {"memory": str(memory_mbytes), "timeout": str(timeout_secs)}
        if max_total_charge_usd is not None:
            params["maxTotalChargeUsd"] = f"{max_total_charge_usd:.4f}"
        qs = urllib.parse.urlencode(params)
        url = f"{self.apify_api_base}/acts/{ACTOR_SLUGS[service]}/run-sync-get-dataset-items?{qs}"
        result = self._request_json("POST", url, payload=actor_input)
        return result if isinstance(result, list) else []


def _serialize_csv(rows: Sequence[Dict[str, Any]], columns: Sequence[str]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(columns), extrasaction="ignore")
    writer.writeheader()
    for item in rows:
        flat: Dict[str, Any] = {}
        for col in columns:
            val = item.get(col)
            if isinstance(val, list):
                flat[col] = "; ".join(str(x) for x in val)
            else:
                flat[col] = val
        writer.writerow(flat)
    return buf.getvalue()


def reviews_to_csv(reviews: Sequence[Dict[str, Any]]) -> str:
    """Export normalized App Store & Google Play reviews to flat CSV."""
    return _serialize_csv(reviews, REVIEW_CSV_COLUMNS)


def contacts_to_csv(websites: Sequence[Dict[str, Any]]) -> str:
    """Export enriched website contacts & social URLs to flat CRM CSV."""
    return _serialize_csv(websites, CONTACT_CSV_COLUMNS)


def domains_to_csv(domains: Sequence[Dict[str, Any]]) -> str:
    """Export domain tech-stack, RDAP, and security audit rows to flat CSV."""
    return _serialize_csv(domains, DOMAIN_CSV_COLUMNS)


def pdf_tables_to_csv(tables: Sequence[Dict[str, Any]]) -> str:
    """Concatenate extracted PDF tables into a single CSV document with page markers."""
    chunks: List[str] = []
    for idx, tbl in enumerate(tables, start=1):
        csv_body = (tbl.get("csv") or "").strip()
        if csv_body:
            chunks.append(f"# Table {idx} (Page {tbl.get('page', '?')})\n{csv_body}")
    return "\n\n".join(chunks) + ("\n" if chunks else "")
