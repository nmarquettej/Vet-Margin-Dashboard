"""Unit test for Shepherd text Revenue & Cost report parsing."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.integrations.shepherd_report import parse_report_text

SAMPLE = """
Revenue & Cost Overview Report
Date: 12/08/2026
Time: 12:30 PM

Sales Margin Analysis

Revenue
"$178,972.85"
Service Sales
"$143,562.58"
Inventory Sales
"$35,410.27"
Cost of Goods Sold (COGS)
"$40,989.50"
COGS %
22.90%
Margin
"$137,983.35"
"""


def test_parse_sales_margin_text() -> None:
    parsed = parse_report_text(SAMPLE)
    assert parsed is not None
    assert round(parsed.revenue, 2) == 178972.85
    assert round(parsed.service_sales, 2) == 143562.58
    assert round(parsed.inventory_sales, 2) == 35410.27
    assert round(parsed.cogs, 2) == 40989.50
    assert round(parsed.gross_margin, 2) == 137983.35


if __name__ == "__main__":
    test_parse_sales_margin_text()
    print("ok")
