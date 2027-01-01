"""
Recipe 1: Cross-Store App Store & Google Play Version-Regression & Bug Monitor.

Usage:
  export APIFY_TOKEN="apify_api_YOUR_TOKEN"
  python3 recipes/appstore_regression_monitor.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apify_mcp_suite import ApifyMcpSuiteClient, reviews_to_csv


def main() -> None:
    client = ApifyMcpSuiteClient()

    # 1. Generate cross-store pain-point & versionRegressionAlert teardowns
    teardown = client.extract_app_pain_points(
        apps=["com.openai.chatgpt", "1232780281"],
        store="auto",
        countries=["us", "gb"],
        sample_size=40,
    )
    for rep in teardown.get("reports", []):
        alert = rep.get("versionRegressionAlert", {})
        print(
            f"[{alert.get('alertLevel', 'unknown').upper()}] {rep.get('appName')} ({rep.get('store')}): "
            f"{alert.get('summary', 'no regression summary')}"
        )

    # 2. Pull recent 1-star to 2-star reviews and export flat triage CSV
    critical = client.get_app_reviews(
        apps=["notion.id", "324684580"],
        countries=["us", "gb"],
        sort_by="mostCritical",
        min_rating=1,
        max_rating=2,
        max_reviews=15,
    )
    csv_text = reviews_to_csv(critical.get("reviews", []))
    print(f"Exported {len(critical.get('reviews', []))} critical reviews ({len(csv_text)} bytes CSV).")


if __name__ == "__main__":
    main()
