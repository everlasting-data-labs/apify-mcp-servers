"""Offline unit, CLI, recipe compilation, and privacy-hygiene tests for apify-mcp-suite-recipes."""

from __future__ import annotations

import csv
import io
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from apify_mcp_suite import (
    ACTOR_SLUGS,
    STANDBY_URLS,
    ApifyMcpSuiteClient,
    contacts_to_csv,
    domains_to_csv,
    pdf_tables_to_csv,
    reviews_to_csv,
)
from apify_mcp_suite.cli import main as cli_main


class SuiteClientTests(unittest.TestCase):
    def test_requires_token(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                ApifyMcpSuiteClient()

    def test_rest_endpoints_across_all_four_actors(self) -> None:
        client = ApifyMcpSuiteClient(apify_token="test_token_suite")
        calls = []

        def fake_req(method, url, **kwargs):
            calls.append((method, url, kwargs))
            return {"ok": True}

        with patch.object(client, "_request_json", side_effect=fake_req):
            client.search_mobile_apps("Notion", store="both", country="us", limit=5)
            client.get_app_reviews(["com.openai.chatgpt", "1232780281"], countries=["us", "gb"], max_rating=2)
            client.extract_app_pain_points(["com.openai.chatgpt"], sample_size=40)
            client.extract_website_contacts("stripe.com", max_subpages=3)
            client.extract_website_schema("apify.com")
            client.batch_enrich_websites(["stripe.com", "linear.app"], max_subpages=2)
            client.analyze_domain_stack("stripe.com", include_rdap=True)
            client.lookup_domain_rdap(["stripe.com", "apify.com"], include_dns=True)
            client.batch_enrich_domains(["shopify.com", "wordpress.org"])
            client.convert_pdf_url("https://arxiv.org/pdf/1706.03762", max_pages=6)
            client.extract_pdf_tables("https://www.irs.gov/pub/irs-pdf/fw9.pdf", max_pages=4)
            client.batch_convert_pdfs(["https://arxiv.org/pdf/1706.03762"], max_pages_per_pdf=4)

        self.assertIn(f"{STANDBY_URLS['appstore']}/api/search?", calls[0][1])
        self.assertIn("maxRating=2", calls[1][1])
        self.assertIn(f"{STANDBY_URLS['appstore']}/api/pain-points?", calls[2][1])
        self.assertIn(f"{STANDBY_URLS['website']}/api/contacts?", calls[3][1])
        self.assertIn(f"{STANDBY_URLS['website']}/api/schema?", calls[4][1])
        self.assertIn(f"{STANDBY_URLS['website']}/api/enrich?", calls[5][1])
        self.assertIn(f"{STANDBY_URLS['domain']}/api/analyze?", calls[6][1])
        self.assertIn(f"{STANDBY_URLS['domain']}/api/rdap?", calls[7][1])
        self.assertIn(f"{STANDBY_URLS['domain']}/api/enrich?", calls[8][1])
        self.assertIn(f"{STANDBY_URLS['pdf']}/api/convert?", calls[9][1])
        self.assertIn(f"{STANDBY_URLS['pdf']}/api/tables?", calls[10][1])
        self.assertEqual(calls[11][0], "POST")
        self.assertIn(f"{STANDBY_URLS['pdf']}/api/batch", calls[11][1])

    def test_batch_sync_uses_tilde_actor_ids(self) -> None:
        client = ApifyMcpSuiteClient(apify_token="test_token_suite")
        seen = []

        def fake_req(method, url, **kwargs):
            seen.append((method, url, kwargs))
            return [{"ok": True}]

        with patch.object(client, "_request_json", side_effect=fake_req):
            for svc in ("appstore", "website", "domain", "pdf"):
                items = client.run_batch_sync(svc, {"sample": True}, max_total_charge_usd=0.05)
                self.assertEqual(len(items), 1)

        for idx, svc in enumerate(("appstore", "website", "domain", "pdf")):
            self.assertIn(f"/acts/{ACTOR_SLUGS[svc]}/run-sync-get-dataset-items?", seen[idx][1])
            self.assertIn("~", ACTOR_SLUGS[svc])
            self.assertIn("maxTotalChargeUsd=0.0500", seen[idx][1])

    def test_mcp_rpc_and_tool_call_parsing(self) -> None:
        client = ApifyMcpSuiteClient(apify_token="test_token_suite")
        mock_rpc = {
            "jsonrpc": "2.0",
            "id": 1,
            "result": {
                "content": [{"type": "text", "text": json.dumps({"domain": "stripe.com", "emailAuthGrade": "A"})}]
            },
        }
        with patch.object(client, "_request_json", return_value=mock_rpc) as mocked:
            parsed = client.mcp_call_tool("domain", "analyze_domain_stack", {"domain": "stripe.com"})

        self.assertEqual(parsed["emailAuthGrade"], "A")
        args, kwargs = mocked.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], f"{STANDBY_URLS['domain']}/mcp")
        self.assertEqual(kwargs["payload"]["method"], "tools/call")

    def test_csv_formatters_all_four_actors(self) -> None:
        rev_csv = reviews_to_csv(
            [
                {
                    "store": "google_play",
                    "appId": "com.openai.chatgpt",
                    "appName": "ChatGPT",
                    "country": "us",
                    "rating": 1,
                    "appVersion": "1.2026.349",
                    "sentiment": "negative",
                    "urgencyScore": 91,
                    "isChurnRisk": True,
                    "isRegressionReport": True,
                    "isFeatureRequest": False,
                    "painPointCategories": ["crashes_stability", "bugs_regressions"],
                    "title": "Crash after update",
                    "body": "App closes immediately.",
                    "postedAt": "2027-01-01T00:00:00Z",
                }
            ]
        )
        rev_rows = list(csv.DictReader(io.StringIO(rev_csv)))
        self.assertEqual(rev_rows[0]["appName"], "ChatGPT")
        self.assertIn("crashes_stability; bugs_regressions", rev_rows[0]["painPointCategories"])

        web_csv = contacts_to_csv(
            [
                {
                    "domain": "apify.com",
                    "organizationName": "Apify",
                    "primaryEmail": "hello@apify.com",
                    "personalWorkEmails": [],
                    "roleInboxEmails": ["hello@apify.com"],
                    "cfDecodedEmailsCount": 0,
                    "primaryPhone": "",
                    "linkedinUrl": "https://www.linkedin.com/company/apify",
                    "xUrl": "https://x.com/apify",
                    "githubUrl": "https://github.com/apify",
                    "hasLlmsTxt": True,
                    "schemaTypes": ["Organization", "WebSite"],
                }
            ]
        )
        web_rows = list(csv.DictReader(io.StringIO(web_csv)))
        self.assertEqual(web_rows[0]["primaryEmail"], "hello@apify.com")
        self.assertEqual(web_rows[0]["hasLlmsTxt"], "True")

        dom_csv = domains_to_csv(
            [
                {
                    "domain": "shopify.com",
                    "httpStatus": 200,
                    "primaryCms": "Shopify",
                    "primaryHostingCdn": "Cloudflare",
                    "isShopify": True,
                    "isWordPress": False,
                    "isCloudflare": True,
                    "emailProvider": "Google Workspace",
                    "dnsProvider": "Cloudflare",
                    "emailAuthGrade": "A",
                    "httpSecurityHeadersGrade": "A",
                    "hasLlmsTxt": False,
                    "registrar": "MarkMonitor",
                    "domainAgeYears": 21.5,
                    "daysUntilDomainExpiry": 400,
                    "tlsProtocol": "TLSv1.3",
                    "sslDaysRemaining": 75,
                    "technologies": ["Shopify", "Cloudflare"],
                }
            ]
        )
        dom_rows = list(csv.DictReader(io.StringIO(dom_csv)))
        self.assertEqual(dom_rows[0]["primaryCms"], "Shopify")
        self.assertEqual(dom_rows[0]["emailAuthGrade"], "A")

        pdf_csv = pdf_tables_to_csv([{"page": 6, "csv": "Model,BLEU\nTransformer,28.4"}])
        self.assertIn("# Table 1 (Page 6)", pdf_csv)
        self.assertIn("Transformer,28.4", pdf_csv)

    def test_cli_exports_csv_cleanly(self) -> None:
        mock_domains = {
            "domains": [
                {
                    "domain": "stripe.com",
                    "httpStatus": 200,
                    "primaryCms": "",
                    "primaryHostingCdn": "Fastly",
                    "isShopify": False,
                    "isWordPress": False,
                    "isCloudflare": False,
                    "emailProvider": "Google Workspace",
                    "dnsProvider": "AWS Route 53",
                    "emailAuthGrade": "A",
                    "httpSecurityHeadersGrade": "A",
                    "hasLlmsTxt": True,
                    "registrar": "SafeNames",
                    "domainAgeYears": 30.1,
                    "daysUntilDomainExpiry": 500,
                    "tlsProtocol": "TLSv1.3",
                    "sslDaysRemaining": 80,
                    "technologies": ["Stripe", "Fastly"],
                }
            ]
        }
        with tempfile.TemporaryDirectory() as td:
            out_file = Path(td) / "domains.csv"
            with patch.object(ApifyMcpSuiteClient, "batch_enrich_domains", return_value=mock_domains):
                rc = cli_main(
                    [
                        "--token",
                        "test_token_suite",
                        "--format",
                        "csv",
                        "--out",
                        str(out_file),
                        "domain-enrich",
                        "--domains",
                        "stripe.com",
                    ]
                )
            self.assertEqual(rc, 0)
            content = out_file.read_text(encoding="utf-8")
            self.assertIn("stripe.com", content)
            self.assertIn("Fastly", content)


class RecipesAndHygieneTests(unittest.TestCase):
    def test_json_configs_valid(self) -> None:
        json_files = sorted((ROOT / "recipes").rglob("*.json"))
        self.assertEqual(len(json_files), 3)
        for jf in json_files:
            parsed = json.loads(jf.read_text(encoding="utf-8"))
            self.assertIn("mcpServers", parsed, f"{jf} missing mcpServers root")

    def test_python_recipes_compile_and_langchain_config(self) -> None:
        py_files = sorted((ROOT / "recipes").rglob("*.py"))
        self.assertGreaterEqual(len(py_files), 5)
        for pf in py_files:
            compile(pf.read_text(encoding="utf-8"), str(pf), "exec")

        sys.path.insert(0, str(ROOT / "recipes"))
        import langchain_suite_agent

        cfg = langchain_suite_agent.build_mcp_suite_config(apify_token="test_token_suite")
        self.assertEqual(set(cfg.keys()), {"appstore", "website", "domain", "pdf"})
        for entry in cfg.values():
            self.assertEqual(entry["transport"], "streamable_http")
            self.assertTrue(entry["url"].endswith("/mcp"))

    def test_zero_secrets_pii_or_unreleased_actors(self) -> None:
        forbidden = [
            (r"apify_api_[A-Za-z0-9]{10,}", "Hardcoded Apify token"),
            (r"ghp_[A-Za-z0-9]{20,}", "Hardcoded GitHub PAT"),
            (r"cuhuuhoang|hoangch|itim\.vn|coccoc", "Personal or employer identifier"),
            (r"bulk-email-syntax-mx-verifier-mcp|polymarket-kalshi-odds-mcp", "Unreleased private actor reference"),
        ]
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts or path.name == "test_suite_cookbook.py":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pattern, label in forbidden:
                self.assertIsNone(
                    re.search(pattern, text, re.I),
                    f"Hygiene failure ({label}) in {path.relative_to(ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
