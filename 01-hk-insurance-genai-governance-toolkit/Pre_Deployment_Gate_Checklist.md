# Pre-Deployment Governance Gate Checklist & Synthetic Decision Record

**System Name:** `FinAssist-HK` (v1.0 — Synthetic Release Candidate)  
**Assessment Date:** December 2026  
**Reviewing Function:** Second Line of Defence (2LOD) — AI Governance & Conduct Risk  
**Decision Options:** `Approve Live Release` | `Approve Controlled Pilot` | **`Hold Live Release (Remediation Required)`**

---

## 1. Pre-Deployment Readiness Checklist (18-Point Gate)

| Gate ID | Governance Check | Status | Evidence Reviewed / Gap Noted |
| :---: | :--- | :---: | :--- |
| **G-01** | Named Use-Case Owner formally assigned with documented escalation authority | **Met** | Ownership Charter signed by Head of Wealth Distribution. |
| **G-02** | Use case registered in Enterprise AI Inventory with materiality tier documented | **Met** | Logged as ID `AI-2026-014` (Tier 1: High Materiality). |
| **G-03** | Scope strictly excludes autonomous client advice or automatic claim/underwriting denial | **Met** | Architecture diagram confirms advisory pre-check support only. |
| **G-04** | HITL workflow enforces licensed human sign-off before any client submission | **Met** | UI blocks case submission without named advisor attestation. |
| **G-05** | QA reviewer performance metrics reviewed to prevent rubber-stamp automation bias | **Partly Met** | Turnaround KPIs adjusted, but override-rate monitoring dashboard not yet live. |
| **G-06** | PII pseudonymization gateway tested against HKID, phone, and medical text fields | **Met** | 200 synthetic FNA records passed masking validation with 0 leaks. |
| **G-07** | Executed Vendor Data Processing Agreement (DPA) with explicit zero-training clause | **Not Met** | **BLOCKER:** Vendor standard terms still permit "service improvement telemetry"; custom HK DPA addendum pending signature. |
| **G-08** | Third-party vendor audit rights & 24-hour breach notification SLA contracted | **Not Met** | **BLOCKER:** Vendor offered 72-hour notification and denied right-to-audit summary reports. |
| **G-09** | Pre-release red-team testing completed for prompt injection & data exfiltration | **Met** | InfoSec red-team report dated Nov 2026; 2 medium findings remediated. |
| **G-10** | Output grounding requires clause-level citations to approved HK product brochures | **Met** | RAG pipeline verified to return brochure section IDs; uncited claims suppressed. |
| **G-11** | Model explainability limitations formally documented for 1LOD & 2LOD users | **Met** | Model Card v1.0 outlines bilingual Cantonese/English edge-case limits. |
| **G-12** | Fairness & bias testing executed across age, thin-file, and language cohorts | **Partly Met** | English & Traditional Chinese tested; thin-file/non-salaried synthetic cohort testing still in progress. |
| **G-13** | Independent 2LOD validation completed on golden suitability dataset (>=95% recall on mismatches) | **Not Met** | **BLOCKER:** Only 1LOD developer self-testing submitted; independent 2LOD validation sign-off pending. |
| **G-14** | Immutable audit logging verified (prompt, model version, output, reviewer override) | **Met** | Logs written to WORM storage with 7-year retention tag. |
| **G-15** | One-click Kill Switch and manual QA fallback SOP tested in staging | **Met** | Staging drill switched to manual checklist within 8 minutes. |
| **G-16** | Client disclosure / PICS wording reviewed by Legal & Compliance | **Met** | Updated notice approved by Legal on 10 Dec 2026. |
| **G-17** | Intermediary training module on AI boundaries & Shadow AI prohibition ready | **Met** | Mandatory 30-minute e-learning module loaded in LMS. |
| **G-18** | Vendor exit plan & alternative model migration runbook documented | **Partly Met** | High-level exit plan drafted; quarterly failover cost estimate pending. |

---

## 2. Synthetic 2LOD Governance Decision Package

### **Verdict: `HOLD LIVE RELEASE` (Re-submit for Controlled Pilot After Remediation)**

**Rationale:**  
Although `FinAssist-HK` demonstrates strong technical grounding (clause-anchored RAG, PII masking, and a verified Kill Switch), releasing the tool to live Hong Kong regulated sales workflows without closing **three material blockers** would breach internal risk appetite and fall short of HKMA ART (Oct 2026) and HK IA governance expectations:
1. **Unresolved Vendor Privacy & Audit Gap (`G-07`, `G-08`):** Standard vendor telemetry terms create unacceptable HK PDPO exposure and weaken third-party accountability.
2. **Absence of Independent 2LOD Validation (`G-13`):** 1LOD developer testing alone cannot verify suitability mismatch detection recall on edge-case insurance products.
3. **Incomplete Cohort Bias & HITL Monitoring Readiness (`G-05`, `G-12`):** Thin-file cohort testing and live override-rate tracking must be operational before scaling beyond sandbox review.

**Mandatory Conditions to Unlock a 30-Day Controlled Pilot (Max 15 Licensed Advisors):**
- Execute binding HK DPA addendum (zero model training, <=24h breach SLA, annual SOC2/audit summary access).
- Complete independent 2LOD validation against a blind 100-case synthetic suitability benchmark (including thin-file and elderly client profiles).
- Activate the weekly HITL override-rate dashboard and confirm zero punitive speed metrics on QA reviewers.
