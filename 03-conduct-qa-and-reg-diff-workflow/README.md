# Project 03: Regulated Sales Suitability QA & Regulatory Change Comparison Workflow

## Overview
This project demonstrates **practical First-Line (1LOD) compliance execution** combined with **controlled, auditable AI-in-Compliance automation**. It directly reflects my Hong Kong insurance conduct workflow (client suitability assessment, pre-submission mismatch interception, and post-sale call-back audit trails) enhanced by disciplined GenAI and Python quality-assurance controls.

## Artifacts Included
1. **[`synthetic_sales_qa_sample.md`](./synthetic_sales_qa_sample.md)** — Two fully synthetic Hong Kong wealth/insurance case reviews (`CASE-SYN-001` Approved vs. `CASE-SYN-002` Pre-Submission Halted) illustrating clear **AI Pre-Check vs. Mandatory HITL Decision Boundaries**.
2. **[`reg_diff_prompt_and_output.md`](./reg_diff_prompt_and_output.md)** — A structured, anti-hallucination System Prompt for regulatory update comparison paired with a worked comparison between the **HKMA 2019 High-Level Principles on AI** and the **HKMA Oct 2026 ART Framework**.
3. **[`synthetic_sales_ledger.csv`](./synthetic_sales_ledger.csv)** & **[`qa_sampling_check.py`](./qa_sampling_check.py)** — A zero-dependency Python compliance sampling script that scans a 12-case synthetic insurance sales ledger and outputs an auditable exception report (flagging risk-tier mismatches, missing disclosures, and overdue post-sale call-backs).

### How to Run the QA Sampling Script Locally
```bash
cd 03-conduct-qa-and-reg-diff-workflow
python3 qa_sampling_check.py
```
