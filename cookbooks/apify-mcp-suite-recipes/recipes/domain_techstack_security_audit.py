"""
Recipe 3: Bulk Domain Tech-Stack, RDAP Expiry, DMARC/SPF & AI-Bot Readiness Auditor.

Usage:
  export APIFY_TOKEN="apify_api_YOUR_TOKEN"
  python3 recipes/domain_techstack_security_audit.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apify_mcp_suite import ApifyMcpSuiteClient, domains_to_csv


def main() -> None:
    client = ApifyMcpSuiteClient()
    result = client.batch_enrich_domains(
        domains=["shopify.com", "stripe.com", "linear.app", "wordpress.org"],
        include_rdap=True,
        include_dns=True,
        include_tls=True,
        include_http_tech_stack=True,
        include_ai_readiness=True,
    )
    domains = result.get("domains", [])
    for d in domains:
        print(
            f"{d.get('domain')}: cms={d.get('primaryCms')} | cdn={d.get('primaryHostingCdn')} | "
            f"emailGrade={d.get('emailAuthGrade')} | httpGrade={d.get('httpSecurityHeadersGrade')} | "
            f"sslDays={d.get('sslDaysRemaining')} | llms.txt={d.get('hasLlmsTxt')}"
        )
    csv_text = domains_to_csv(domains)
    print(f"\nGenerated domain intelligence CSV ({len(csv_text.splitlines()) - 1} rows).")


if __name__ == "__main__":
    main()
