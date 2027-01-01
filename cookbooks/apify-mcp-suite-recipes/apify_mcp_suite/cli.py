"""Zero-dependency CLI for Everlasting Data Labs' 4 Pure-HTTP MCP Suite Actors."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .client import (
    ApifyMcpSuiteClient,
    contacts_to_csv,
    domains_to_csv,
    pdf_tables_to_csv,
    reviews_to_csv,
)


def _emit(text: str, out_path: Optional[str]) -> None:
    if out_path:
        Path(out_path).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
        if not text.endswith("\n"):
            sys.stdout.write("\n")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="apify-mcp-suite",
        description="Query Everlasting Data Labs' 4 Pure-HTTP MCP Suite Actors on Apify.",
    )
    p.add_argument("--token", help="Apify API token (defaults to APIFY_TOKEN env var).")
    p.add_argument("--format", choices=["json", "csv"], default="json", help="Output format.")
    p.add_argument("--out", help="Optional output file path.")

    sub = p.add_subparsers(dest="command", required=True)

    p_rev = sub.add_parser("appstore-reviews", help="Fetch Google Play & Apple App Store reviews.")
    p_rev.add_argument("--apps", nargs="+", required=True)
    p_rev.add_argument("--store", default="auto", choices=["auto", "apple", "google_play"])
    p_rev.add_argument("--countries", nargs="+", default=["us"])
    p_rev.add_argument("--min-rating", type=int, default=1)
    p_rev.add_argument("--max-rating", type=int, default=5)
    p_rev.add_argument("--max-reviews", type=int, default=20)

    p_pp = sub.add_parser("appstore-pain-points", help="Generate pain-point & regression alert reports.")
    p_pp.add_argument("--apps", nargs="+", required=True)
    p_pp.add_argument("--countries", nargs="+", default=["us", "gb"])
    p_pp.add_argument("--sample-size", type=int, default=40)

    p_web = sub.add_parser("website-contacts", help="Enrich websites with emails, socials & JSON-LD.")
    p_web.add_argument("--urls", nargs="+", required=True)
    p_web.add_argument("--max-subpages", type=int, default=2)

    p_dom = sub.add_parser("domain-enrich", help="Analyze domain tech-stack, RDAP, DNS & SSL.")
    p_dom.add_argument("--domains", nargs="+", required=True)
    p_dom.add_argument("--rdap-only", action="store_true")

    p_pdf = sub.add_parser("pdf-convert", help="Convert public PDF URL to Markdown, tables & RAG chunks.")
    p_pdf.add_argument("--url", required=True)
    p_pdf.add_argument("--max-pages", type=int, default=10)
    p_pdf.add_argument("--tables-only", action="store_true")

    p_tools = sub.add_parser("mcp-tools", help="List live readOnlyHint MCP tools for a service.")
    p_tools.add_argument("--service", required=True, choices=["appstore", "website", "domain", "pdf"])

    p_call = sub.add_parser("mcp-call", help="Invoke an MCP tool over Streamable HTTP JSON-RPC 2.0.")
    p_call.add_argument("--service", required=True, choices=["appstore", "website", "domain", "pdf"])
    p_call.add_argument("--tool", required=True)
    p_call.add_argument("--args", default="{}", help="JSON object of tool arguments.")

    return p


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    client = ApifyMcpSuiteClient(apify_token=args.token)

    if args.command == "appstore-reviews":
        data = client.get_app_reviews(
            args.apps,
            store=args.store,
            countries=args.countries,
            min_rating=args.min_rating,
            max_rating=args.max_rating,
            max_reviews=args.max_reviews,
        )
        out = reviews_to_csv(data.get("reviews", [])) if args.format == "csv" else json.dumps(data, indent=2)
        _emit(out, args.out)
        return 0

    if args.command == "appstore-pain-points":
        data = client.extract_app_pain_points(
            args.apps, countries=args.countries, sample_size=args.sample_size
        )
        _emit(json.dumps(data, indent=2), args.out)
        return 0

    if args.command == "website-contacts":
        data = client.batch_enrich_websites(args.urls, max_subpages=args.max_subpages)
        out = contacts_to_csv(data.get("websites", [])) if args.format == "csv" else json.dumps(data, indent=2)
        _emit(out, args.out)
        return 0

    if args.command == "domain-enrich":
        if args.rdap_only:
            data = client.lookup_domain_rdap(args.domains)
            _emit(json.dumps(data, indent=2), args.out)
        else:
            data = client.batch_enrich_domains(args.domains)
            out = domains_to_csv(data.get("domains", [])) if args.format == "csv" else json.dumps(data, indent=2)
            _emit(out, args.out)
        return 0

    if args.command == "pdf-convert":
        if args.tables_only:
            data = client.extract_pdf_tables(args.url, max_pages=args.max_pages)
            out = pdf_tables_to_csv(data.get("tables", [])) if args.format == "csv" else json.dumps(data, indent=2)
        else:
            data = client.convert_pdf_url(args.url, max_pages=args.max_pages)
            out = pdf_tables_to_csv(data.get("tables", [])) if args.format == "csv" else json.dumps(data, indent=2)
        _emit(out, args.out)
        return 0

    if args.command == "mcp-tools":
        tools = client.mcp_list_tools(args.service)
        _emit(json.dumps(tools, indent=2), args.out)
        return 0

    if args.command == "mcp-call":
        parsed_args = json.loads(args.args)
        data = client.mcp_call_tool(args.service, args.tool, parsed_args)
        _emit(json.dumps(data, indent=2), args.out)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
