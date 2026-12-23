# Executive Governance & Risk Audit Memo: Algorithmic Insurance Claim Denials

**Case Benchmark:** UnitedHealth Group / Optum — `nH Predict` Post-Acute Care Algorithm (*Lokken v. UnitedHealth Group* & Public Oversight Findings)  
**Prepared By:** ZHU Tao (AI Governance & Insurance Conduct Research)  
**Purpose:** Extract transferable AI governance, explainability, and Human-in-the-Loop (HITL) risk lessons for Hong Kong-regulated insurers and financial institutions.

---

## 1. Executive Summary & Governance Verdict

### Case Background (Public Record)
Beginning in 2023, investigative reporting by *STAT News* (March & November 2023), a U.S. Senate Permanent Subcommittee on Investigations majority staff report (October 2024), and a putative class-action lawsuit (*Estate of Gene B. Lokken v. UnitedHealth Group*) scrutinized the use of `nH Predict`, a proprietary predictive tool developed by Optum, in evaluating post-acute rehabilitation coverage for elderly Medicare Advantage beneficiaries. Plaintiffs and investigative reports alleged that the algorithm projected standardized recovery durations from historical averages, conflicted with treating physicians' individualized assessments, and contributed to sharply rising post-acute denial rates (reported by the Senate subcommittee as rising from 10.9% in 2020 to 22.7% in 2022), while plaintiffs further alleged high reversal rates on formal appeal. In March 2026, the federal court ordered broad discovery covering pre-deployment and governance records as the case advanced toward class certification. *(Note: Litigation has not been adjudicated on the merits, and UnitedHealth Group denies using `nH Predict` as the sole basis for coverage determinations, maintaining that decisions follow CMS criteria and plan terms.)*

### Governance Verdict
Regardless of final litigation outcomes, the governance failure patterns highlighted by this benchmark expose an **unacceptable high-risk control architecture** for regulated insurers: deploying an opaque, population-average predictive model into life- or health-critical claim decisions without independent explainability, individualized justification, and genuinely empowered human oversight converts insurance from mutual risk-pooling into severe conduct, legal, and reputational exposure.

---

## 2. Root-Cause Control Breakdown (4 Governance Failure Modes)

| Failure Mode | Observed Vulnerability Pattern | Enterprise Risk & Ethical Implication |
| :--- | :--- | :--- |
| **1. External Opacity & Auditability Deficit** | Proprietary model logic and underlying weightings are shielded behind trade-secret claims, limiting inspection by policyholders, physicians, and external reviewers. | Violates transparency expectations; strips affected customers of meaningful agency to check factual errors or challenge adverse decisions. |
| **2. "What Is" vs. "What Ought to Be" Scope Creep** | Historical recovery averages for typical cohorts are treated as normative cutoffs for atypical, high-comorbidity individual patients. | Confuses descriptive statistical prediction with contractual coverage entitlements and individualized clinical need (model misuse / scope violation). |
| **3. Formalistic HITL ("Moral Crumple Zone")** | Claiming "humans make the final decision" while exposing frontline reviewers to strict productivity/adherence targets or withholding model interpretability. | Degrades Human-in-the-Loop oversight into nominal compliance: frontline staff absorb moral blame without real authority or time to override algorithmic nudges. |
| **4. Epistemic Dismissal & Appeal-Friction Risk** | Unexplained algorithmic scores systematically outweigh treating doctors' clinical testimony and frail patients' lived evidence, while prolonged appeals deter vulnerable claimants. | Triggers severe Fair Treatment of Customers (FTC) and conduct-risk breaches; high appeal-overturn rates signal systemic 1LOD decision defects rather than effective cost control. |

---

## 3. Hong Kong Regulatory Crosswalk

If a Hong Kong-authorized insurer deployed a comparable third-party claims or underwriting AI tool without structural safeguards, it would directly conflict with emerging Hong Kong supervisory expectations:

| Hong Kong Regulatory Standard | Specific Principle Triggered | Required Local Control Standard |
| :--- | :--- | :--- |
| **HK Insurance Authority (IA) AI Governance Pillars** | *Governance & Accountability; Disclosure; Operational Resilience* | Insurers retain full accountability for outsourced/third-party AI outcomes; high-stakes claim decisions require fair customer treatment, clear disclosure, and robust appeal mechanisms. |
| **HKMA ART Framework (Oct 2026 Reference Benchmark)** | *Accountability (Named Owner & Effective Human Oversight); Trust (Explainability & Fair Treatment)* | Human oversight must evolve beyond rubber-stamping: reviewers must hold genuine authority, time, and interpretable context to intervene or override AI outputs. |
| **HK PDPO & Contractual Conduct Principles** | *Data Accuracy & Fair Collection / Transparent Notice* | Relying on unverified population proxies to override individual medical facts creates accuracy and unfair-treatment liabilities under Hong Kong consumer protection norms. |

---

## 4. Actionable 4-Point Remediation Control Plan

Drawing on **Cynthia Rudin's interpretable-by-design principle** (imposing a strict burden of justification before deploying black-box models in high-stakes decisions) and Three-Lines-of-Defence governance:

1. **Interpretable-First Procurement Gate:** Prohibit opaque third-party black-box models in adverse claim or underwriting determinations unless the vendor passes independent 2LOD validation proving no interpretable white-box or rule-based model can achieve comparable accuracy, accompanied by contractual audit rights.
2. **Individualized, Contrastive Denial Notices:** Mandate that every adverse claim decision cite specific policy terms, individual clinical records reviewed, and actionable appeal criteria—explicitly banning generic "algorithmic threshold not met" templates (preventing post-hoc *fairwashing*).
3. **Quota-Free, Empowered HITL & Independent Clinical Escalation:** Remove strict adherence or turnaround-time penalties from human claim reviewers; route any conflict between an AI risk flag and a treating physician's assessment to an independent clinician with full override authority.
4. **Continuous 2LOD Conduct Monitoring (Overturn-Rate KRIs):** Track quarterly **Appeal Overturn Rates**, **AI-Override Rates**, and **Customer Complaint Trends** as Board-level Key Risk Indicators (KRIs). Automatically freeze model usage (Kill Switch) if overturn rates breach pre-defined tolerance thresholds.

---

## 5. Public References
1. Ross, Casey, and Bob Herman. *"Denied by AI: How Medicare Advantage plans use algorithms to cut off care for seniors in need."* **STAT News**, March 13, 2023.
2. Ross, Casey, and Bob Herman. *"UnitedHealth pushed employees to follow an algorithm to cut off Medicare patients' rehab care."* **STAT News**, November 14, 2023.
3. U.S. Senate Permanent Subcommittee on Investigations. *Majority Staff Report on Refusal of Recovery: How Medicare Advantage Insurers Have Denied Patients Access to Post-Acute Care*, October 2024.
4. *Estate of Gene B. Lokken et al. v. UnitedHealth Group, Inc.* (D. Minn.) — Public docket coverage of March 2026 discovery rulings.
5. Rudin, Cynthia. *"Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead."* **Nature Machine Intelligence**, 1(5), 206–215 (2019).
6. Hong Kong Monetary Authority (HKMA). *Circular: Responsible Adoption of Artificial Intelligence (ART Framework, Ref: B1/15C)*, October 15, 2026.
