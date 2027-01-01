"""
Recipe 2: B2B Website Contact, Cloudflare Email Decoder & Schema.org JSON-LD Enricher.

Usage:
  export APIFY_TOKEN="apify_api_YOUR_TOKEN"
  python3 recipes/website_b2b_contact_enricher.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apify_mcp_suite import ApifyMcpSuiteClient, contacts_to_csv


def main() -> None:
    client = ApifyMcpSuiteClient()
    result = client.batch_enrich_websites(
        urls=["stripe.com", "apify.com", "linear.app"],
        max_subpages=2,
    )
    websites = result.get("websites", [])
    for site in websites:
        print(
            f"{site.get('domain')}: email={site.get('primaryEmail')} | "
            f"cfDecoded={site.get('cfDecodedEmailsCount', 0)} | "
            f"linkedin={site.get('linkedinUrl')} | llms.txt={site.get('hasLlmsTxt')}"
        )
    csv_text = contacts_to_csv(websites)
    print(f"\nGenerated CRM CSV ({len(csv_text.splitlines()) - 1} rows).")


if __name__ == "__main__":
    main()
