"""
1LOD Compliance Pre-Check & QA Sampling Script (Synthetic Portfolio Demo)
-------------------------------------------------------------------------
Author: ZHU Tao
Purpose:
    Demonstrates deterministic, fully explainable pre-screening of a synthetic
    Hong Kong insurance sales ledger to flag suitability and audit-trail
    exceptions for mandatory Human-in-the-Loop (HITL) QA review.

Governance Principle:
    This script ONLY flags exceptions and preserves audit traceability.
    Final suitability approval or pre-submission interception remains strictly
    under licensed human / 1LOD QA authority.
"""

import csv
from pathlib import Path

LEDGER_PATH = Path(__file__).parent / "synthetic_sales_ledger.csv"


def run_qa_checks(csv_path: Path) -> None:
    total_cases = 0
    flagged_cases = []

    with csv_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_cases += 1
            flags = []

            client_risk = int(row["client_risk_tier"])
            product_risk = int(row["product_risk_tier"])
            client_horizon = int(row["client_horizon_yrs"])
            product_lockin = int(row["product_lockin_yrs"])

            # Rule 1: Product risk tier must not exceed client risk tolerance
            if product_risk > client_risk:
                flags.append(
                    f"RISK_MISMATCH (Product Tier {product_risk} > Client Tier {client_risk})"
                )

            # Rule 2: Lock-in horizon must not exceed declared liquidity horizon
            if product_lockin > client_horizon:
                flags.append(
                    f"LIQUIDITY_CONFLICT (Lock-in {product_lockin}y > Horizon {client_horizon}y)"
                )

            # Rule 3: Mandatory FNA & Disclosure signatures
            if row["fna_signed"].strip().lower() != "yes":
                flags.append("MISSING_FNA_SIGNATURE")
            if row["disclosure_signed"].strip().lower() != "yes":
                flags.append("MISSING_MANDATORY_DISCLOSURE")

            # Rule 4: Post-sale call-back verification
            if row["callback_completed"].strip().lower() != "yes":
                flags.append("PENDING_POST_SALE_CALLBACK")

            if flags:
                flagged_cases.append((row["case_id"], row["submission_date"], row["premium_hkd"], flags))

    passed = total_cases - len(flagged_cases)
    print("=" * 72)
    print("1LOD INSURANCE SUITABILITY & AUDIT-TRAIL QA EXCEPTION REPORT (SYNTHETIC)")
    print("=" * 72)
    print(f"Total Cases Scanned : {total_cases}")
    print(f"Clean Pass Cases    : {passed} ({passed / total_cases * 100:.1f}%)")
    print(f"Flagged for HITL QA : {len(flagged_cases)} ({len(flagged_cases) / total_cases * 100:.1f}%)")
    print("-" * 72)

    for case_id, sub_date, prem, flags in flagged_cases:
        print(f"[{case_id}] Date: {sub_date} | Premium: HKD {int(prem):,}")
        for flg in flags:
            print(f"   -> FLAG: {flg}")
        print("   -> ACTION: Route to 1LOD QA Reviewer (Human Sign-Off Mandatory)")
    print("=" * 72)


if __name__ == "__main__":
    run_qa_checks(LEDGER_PATH)
