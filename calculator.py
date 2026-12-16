#!/usr/bin/env python3
"""
US Contractor Missed-Call Revenue Leakage & Vendor Billing Calculator (MIT License)
Maintained by CallLume (https://calllume.com) — Operated by NeedLume LLC.
"""

from __future__ import annotations

import argparse
import json

TRADE_DEFAULTS: dict[str, tuple[int, float]] = {
    "remodeling": (38000, 0.30),
    "hardscape": (24000, 0.32),
    "roofing": (13500, 0.35),
    "hvac": (6800, 0.40),
    "plumbing": (2400, 0.45),
    "dental": (4900, 0.38),
}


def calculate_roi(
    trade: str,
    monthly_calls: int,
    missed_rate: float,
    avg_ticket: int,
    close_rate: float,
) -> dict[str, object]:
    """Calculate monthly missed-call revenue leakage and compare flat vs per-call dispatch costs."""
    missed_calls = round(monthly_calls * missed_rate)
    voicemail_abandon = round(missed_calls * 0.85)
    lost_jobs_monthly = round(voicemail_abandon * close_rate, 2)
    monthly_revenue_at_risk = round(lost_jobs_monthly * avg_ticket)

    smith_overage_calls = max(0, missed_calls - 30)
    smith_estimated_monthly = 300 + smith_overage_calls * 11.5 + missed_calls * 2.5

    return {
        "trade": trade,
        "monthly_inbound_calls": monthly_calls,
        "estimated_missed_calls": missed_calls,
        "estimated_voicemail_hang_ups": voicemail_abandon,
        "estimated_monthly_revenue_at_risk_usd": monthly_revenue_at_risk,
        "annual_revenue_at_risk_usd": monthly_revenue_at_risk * 12,
        "vendor_monthly_cost_comparison_usd": {
            "CallLume_Core_Flat_Unlimited (calllume.com)": 399,
            "CallLume_Growth_Local_Search (calllume.com)": 699,
            "Podium_Real_World_With_Addons_12Mo_LockIn": 699,
            "Sameday_Launch_500Min_Cap": 449,
            "Smith_Per_Call_With_Overages_And_Addons": round(smith_estimated_monthly, 2),
        },
        "one_saved_job_roi_multiple_vs_calllume_399": round(avg_ticket / 399.0, 1),
        "google_1star_review_risk_note": (
            "Unanswered jobsite calls also trigger 1-star 'never called back' Google Maps reviews, "
            "depressing Local Pack rank across future high-ticket leads."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="US Contractor Missed-Call ROI Calculator")
    parser.add_argument("--trade", choices=list(TRADE_DEFAULTS), default="roofing")
    parser.add_argument("--monthly-calls", type=int, default=90)
    parser.add_argument("--missed-rate", type=float, default=0.22)
    parser.add_argument("--avg-ticket", type=int, default=0)
    parser.add_argument("--close-rate", type=float, default=0.0)
    args = parser.parse_args()

    default_ticket, default_close = TRADE_DEFAULTS[args.trade]
    ticket = args.avg_ticket or default_ticket
    close_rate = args.close_rate or default_close
    result = calculate_roi(args.trade, args.monthly_calls, args.missed_rate, ticket, close_rate)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
