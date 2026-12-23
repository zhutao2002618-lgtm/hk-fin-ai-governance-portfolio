# Controlled GenAI Workflow: Regulatory Update Comparison (Anti-Hallucination Design)

## Design Principle
In regulated Hong Kong financial compliance, unconstrained LLM summarization creates unacceptable hallucination risk. This workflow enforces **four mandatory guardrails**:
1. **Closed-World Source Grounding:** The model may only compare text explicitly supplied in `[DOC_OLD]` and `[DOC_NEW]`.
2. **Exact Section Citation:** Every extracted obligation must quote the source section/date or explicitly output `[NOT SPECIFIED IN SOURCE]`.
3. **Actionable Gap Mapping:** Differences must translate into concrete 1LOD/2LOD control impacts.
4. **Mandatory Human Review Flagging:** Ambiguous terms (e.g., "proportionate", "material") must be routed to Legal/Compliance for interpretive sign-off.

---

## 1. Structured System Prompt Template

```text
ROLE: You are a Hong Kong Financial Regulatory Compliance Analyst assistant supporting 2LOD gap analysis.

TASK: Compare [DOC_OLD] and [DOC_NEW] and produce a structured Regulatory Delta Table.

STRICT GUARDRAILS:
1. Rely ONLY on the provided texts. Do NOT invent statutory citations, deadlines, or penalties not present in the source.
2. For every row, cite the exact document title/date/pillar from both texts. If a requirement is newly introduced in [DOC_NEW], write "Not explicitly addressed in [DOC_OLD]".
3. Identify at least 3 "Human Legal/Compliance Review Required" items where supervisory terms require institutional risk-appetite interpretation.
4. Never make final legal compliance determinations; frame all outputs as "Draft Gap Analysis for 2LOD Review".

OUTPUT FORMAT:
- Markdown Table: | Governance Theme | Previous Baseline ([DOC_OLD]) | Updated Expectation ([DOC_NEW]) | 1LOD/2LOD Control Action | Human Review Flag |
- Section 2: Ambiguities Requiring Compliance Officer Sign-Off.
```

---

## 2. Worked Output Sample: HKMA AI Principles (2019) vs. HKMA ART Framework (Oct 2026)

> **Sources Compared:**  
> - `[DOC_OLD]`: HKMA *High-level Principles on Artificial Intelligence* (1 November 2019)  
> - `[DOC_NEW]`: HKMA Circular *Responsible Adoption of Artificial Intelligence* & *ART Framework Supervisory Guidance* (Ref: B1/15C, 15 October 2026)  
> **Status:** *Draft Gap Analysis — Pending 2LOD Compliance Officer Review*

| Governance Theme | Previous Baseline (HKMA Nov 2019) | Updated Expectation (HKMA Oct 2026 ART Framework) | 1LOD/2LOD Control Action | Human Review Flag |
| :--- | :--- | :--- | :--- | :---: |
| **Overarching Architecture** | 12 high-level principles across Governance, Application Design & Development, Ongoing Monitoring, and Consumer Protection. | Re-anchored around three defining pillars—**Accountability, Resilience, and Trust (ART)**—superseding the 2019 principles and aligning with FSB Sound Practices (Oct 2026). | Map existing internal AI Policy clauses directly to the three ART pillars and update Board Risk Committee reporting taxonomy. | Low |
| **Use-Case Ownership** | General Board & senior management accountability for AI outcomes. | Explicit expectation to **develop an overall Board-approved AI strategy** and **designate a specific "owner" for each deployed AI use case** responsible for authority limits, controls, and remediation. | Add a mandatory `Named_Use_Case_Owner` field to the Enterprise AI Inventory and obtain sign-off for all legacy and GenAI tools. | Medium |
| **Human Oversight Evolution** | Focused broadly on human oversight and accountability for traditional predictive models. | Explicitly recognizes oversight must evolve proportionately across **Human-in-the-Loop (HITL)**, **Human-on-the-Loop (HOTL)**, and **Human-in-Command**, matched to use-case materiality and autonomy. | Define a formal Oversight Tiering Matrix specifying which customer-facing workflows strictly require HITL vs. HOTL. | **High (2LOD Sign-off)** |
| **GenAI & Agentic AI Scope** | Predated mainstream Generative AI and autonomous multi-step AI agents. | Incorporates practical lessons from GenA.I. Sandbox Cohort 2 and attaches a **Concept Note on Governance of Agentic A.I.** (exploring intent-anchored accountability, material AI agent registry, and intervention mechanisms). | Establish a pre-approval freeze on autonomous multi-step AI agents until an Agent Registry and Kill-Switch standard are approved. | **High (2LOD Sign-off)** |
| **Lifecycle & Third-Party Assurance** | Required vendor due diligence and model validation for traditional analytics. | Reinforces full-lifecycle auditable records, proportionate materiality assessment, and binding contractual safeguards plus ongoing monitoring for external AI service providers. | Update TPRM questionnaires to include LLM data-retention/retraining prohibitions, model-drift notifications, and audit-log retention. | Medium |

### Ambiguities Flagged for Mandatory Human Compliance Review
1. **Definition of "Material" Use Case / Agent:** The circular requires controls "commensurate with materiality and risks"—2LOD Compliance and Risk must set quantitative thresholds (e.g., customer-facing financial advice, credit/claim impact, or HKD exposure limit) to classify Tier 1 vs. Tier 2 use cases.
2. **Boundary Between HOTL and HITL in Advisory Workflows:** Where GenAI drafts client communications or suitability summaries, Legal & Compliance must confirm whether licensed human pre-approval (HITL) remains mandatory under Hong Kong insurance/wealth conduct codes.
3. **Upcoming Agentic AI Consultation Tracking:** Monitor the forthcoming HKMA detailed discussion paper on Agentic AI governance and coordinate cross-sector alignment with Hong Kong IA and SFC updates under GenA.I. Sandbox++.
