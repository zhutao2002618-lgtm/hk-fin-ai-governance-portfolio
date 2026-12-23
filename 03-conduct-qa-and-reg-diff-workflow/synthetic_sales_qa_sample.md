# Synthetic 1LOD Insurance Suitability & Disclosure QA Case Files

> **Notice:** Both cases below are **100% synthetic training/portfolio constructs** modeled on standard Hong Kong regulated insurance suitability and Financial Needs Analysis (FNA) controls. No real client or institutional data is used.

---

## Controlled Workflow Architecture: Where AI Assists vs. Where Humans Decide

| Workflow Stage | Permitted Controlled AI Assistance | Mandatory Human-in-the-Loop (HITL) Authority | Audit Trail Logged |
| :--- | :--- | :--- | :--- |
| **1. Document Completeness Pre-Check** | Scan FNA & application fields for blank entries, date inconsistencies, or missing signatures. | Intermediary / 1LOD QA verifies raw identity & source-of-funds proofs. | Missing-field checklist + timestamp |
| **2. Risk & Liquidity Matching** | Flag numeric mismatches (e.g., `Product Risk > Client Risk` or `Lock-in > Liquidity Horizon`). | Licensed advisor & 1LOD QA evaluate nuanced client circumstances and make suitability judgment. | Exception flag + written rationale |
| **3. Pre-Submission Interception** | Generate structured summary of risk conflicts citing specific brochure clauses. | **Exclusive Human Decision:** Approve submission or halt & redesign recommendation. | Signed interception/remediation record |
| **4. Post-Sale Call-Back QA** | Transcribe & structure call-back checklist items with timestamps. | Human QA officer listens to flagged segments and signs off final compliance pass/fail. | Call log ID + QA reviewer sign-off |

---

## Case File A: `CASE-SYN-001` — Compliant Pass (Approved)

* **Synthetic Client Profile:** Age 34, salaried Hong Kong resident, stable monthly surplus HKD 18,000, emergency reserve >= 12 months, **Risk Tolerance: Balanced (Tier 3/5)**, Liquidity Horizon: >= 10 years, Objective: Long-term family protection & retirement savings.
* **Proposed Product:** Participating Whole-Life Protection & Savings Plan — **Product Risk: Tier 3/5**, Recommended Holding Horizon: 10+ years, Annual Premium: HKD 60,000 (within 30% annual disposable surplus threshold).
* **KYC & Funding Check:** Identity verified; funding from verified HK salary account (consistent with declared income).
* **Automated Pre-Check Result:** `0 Hard Flags` (Risk Tier Match: `3 <= 3`; Liquidity Match: `10y <= 10y`; All FNA & Benefit Illustration signatures present).
* **Mandatory Disclosure & Call-Back Verification:** Confirmed client understood non-guaranteed dividend illustrations, early surrender loss risk, and 21-day cooling-off period during recorded post-sale call-back.
* **1LOD Human QA Verdict:** **`PASS — Audit Trail Complete`** (Archived under standardized naming rule `202612_SYN001_FNA_BI_Callback_PASS`).

---

## Case File B: `CASE-SYN-002` — Risk & Liquidity Mismatch (**Pre-Submission Halted**)

* **Synthetic Client Profile:** Age 62, nearing retirement, liquid savings HKD 400,000, plans to use HKD 300,000 within 2–3 years for family housing down-payment support, **Risk Tolerance: Conservative (Tier 1/5)**, Limited investment experience.
* **Proposed Product (Initial Draft):** Investment-Linked Assurance Scheme (ILAS) with equity-heavy underlying funds — **Product Risk: Tier 4/5**, Early Surrender Penalty Period: 5 years, Proposed Single/Annualized Contribution: HKD 250,000.
* **Automated Pre-Check Result:** **`2 CRITICAL EXCEPTIONS FLAGGED`**
  1. `RISK_TIER_MISMATCH`: Product Risk (`Tier 4`) exceeds Client Risk Tolerance (`Tier 1`) by 3 levels.
  2. `LIQUIDITY_HORIZON_CONFLICT`: 5-year surrender charge period conflicts with declared 2–3 year liquidity need (62.5% of liquid reserves locked).
* **1LOD Human Intervention & Action Taken:**
  - **Submission Halted** prior to policy application dispatch.
  - Conducted follow-up suitability review with client; documented explicit mismatch rationale in case file.
  - Replaced recommendation with a short-term capital-preservation / conservative protection option aligned with Tier 1 risk and liquidity constraints (or declined sale where no suitable product existed).
* **1LOD Human QA Verdict:** **`HALTED PRE-SUBMISSION — Re-Matched / Escalated`** (Demonstrates effective First-Line control preventing mis-selling and future complaint liability).
