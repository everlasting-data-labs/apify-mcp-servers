"""
Recipe 4: PDF to 2-Column LLM Markdown, Structured Tables & 512-Token Semantic RAG Chunks.

Usage:
  export APIFY_TOKEN="apify_api_YOUR_TOKEN"
  python3 recipes/pdf_rag_table_pipeline.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apify_mcp_suite import ApifyMcpSuiteClient, pdf_tables_to_csv


def main() -> None:
    client = ApifyMcpSuiteClient()
    doc = client.convert_pdf_url(
        url="https://arxiv.org/pdf/1706.03762",
        max_pages=8,
        extract_tables=True,
        generate_chunks=True,
        chunk_size_tokens=512,
        chunk_overlap_tokens=64,
    )
    print(
        f"{doc.get('fileName')}: pages={doc.get('pagesProcessed')}/{doc.get('totalPages')} | "
        f"tables={doc.get('tableCount')} | chunks={doc.get('chunkCount')} | "
        f"citations={doc.get('citationCount')}"
    )
    tables_csv = pdf_tables_to_csv(doc.get("tables", []))
    print(f"Extracted CSV tables payload: {len(tables_csv)} bytes.")


if __name__ == "__main__":
    main()
