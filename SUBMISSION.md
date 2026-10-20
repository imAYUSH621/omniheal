# OmniHeal — Official Hackathon Submission Package
**Event:** Omnirush Agentic Buildathon 2026 (Unstop)  
**Project Name:** OmniHeal  
**Tagline / Elevator Pitch:** Autonomous Semantic Data Incident Remediation & Invariant Verification Engine powered by OmniRush Agentic CLI  
**Author:** AYUSH ANAND (`imAYUSH621` / `2023ugec092@nitjsr.ac.in`)  
**Repository:** `https://github.com/imAYUSH621/omniheal`  
**License:** Apache 2.0  

---

## 1. Project Overview & Inspiration
In modern production pipelines, the most catastrophic outages are not crash loops or out-of-memory errors where alarms fire immediately. The most expensive failures are **"silent semantic data corruptions"**:
- Upstream payment or logistics partners modify an API schema or currency payload (e.g., streaming monetary amounts in cents rather than dollars).
- Ingestion pipelines run without crashing, schema validators pass, and cloud infrastructure dashboards remain 100% green.
- Meanwhile, downstream executive revenue metrics, customer billing, and KPI dashboards suddenly spike by **80x–100x**, corrupting financial reports and automated billing loops.

Human SREs and analytics engineers typically spend 6 to 18 hours manually inspecting lineage graphs, running exploratory SQL queries, diagnosing root causes, and testing ad-hoc fixes.

**OmniHeal** solves this permanently by deploying an autonomous, evidence-gated incident remediation agent that operates via a deterministic **READ → PROVE → ACT → VERIFY → WRITE** closed loop.

---

## 2. What OmniHeal Does
Given a symptom report (e.g. *"Executive revenue jumped 80x on 2026-08-09, is this real?"*), OmniHeal autonomously:
1. **Traverses Dependency Lineage:** Recursively inspects data assets from raw ingestion tables through staging transforms to business reporting marts in DuckDB.
2. **Generates & Tests Competing Hypotheses:** Evaluates potential failure vectors (FX rate staleness, customer churn anomalies, currency conversion shifts) and eliminates non-causal factors using quantitative statistical distributions.
3. **Enforces Machine Evidence Gates (Anti-Hallucination):** Strictly forbids the LLM from confirming a root cause without citing verified statistical profiling metrics (`profile` or `baseline_comparison`). Citing contradictory numbers automatically fails the gate.
4. **Proposes Scoped SQL Transforms:** Synthesizes a minimal, targeted patch on the affected transform (`pipeline/transforms/stg_orders.sql`). Downstream masking or arbitrary file mutation is forbidden.
5. **Runs 32/32 Pipeline Invariants:** Rebuilds the warehouse and verifies all 32 semantic invariants (revenue continuity, median AOV bounds, max order limits) before human sign-off.
6. **Produces Reviewable Git Artifacts:** Generates unified diffs, structured incident postmortems, and pull-request payloads.

---

## 3. How OmniRush CLI is Utilized
OmniHeal leverages the **OmniRush CLI** agent runtime:
- **Worktree Isolation:** Isolates failing transforms into disposable git worktrees (`omnirush agents`) to verify patches without corrupting the production branch.
- **Headless Invariant Driver:** Executes automated test passes and code diagnostics.
- **Verifiable Session Accounting:** Authenticated under `imAYUSH621` on the OmniRush network with active session recording and quota utilization.

---

## 4. Ground Truth Verification & Judge Reproducibility
Judges can verify the entire 90-test verification suite locally in **under 21 seconds** with **zero external API keys**, **zero Docker containers**, and **zero cloud dependencies**:

```bash
# 1. Clone repository
git clone https://github.com/imAYUSH621/omniheal.git
cd omniheal

# 2. Run the deterministic Judge Check Harness
python run_judge.py
```

### Verified Output:
```
================================================================================
                      OMNIHEAL VERIFICATION SCORECARD
================================================================================
 Backend Unit Tests        : 58/58 tests PASSED                  [PASS]
 Pipeline Invariants       : 32/32 invariants PASSED             [PASS]
 Security Audit            : 0 secrets found across 164 files    [PASS]
--------------------------------------------------------------------------------
 Total Verification Duration: 19.23s
 Zero external API keys required | 100% Reproducible Judge Harness
================================================================================

>>> ALL VERIFICATION INVARIANTS PASSED (READY FOR SUBMISSION) <<<
```

---

## 5. Technology Stack
- **Agent Orchestration & CLI:** OmniRush CLI 2.6.1, Python 3.11, Pydantic 2.8, Click/Typer
- **Data Engine & Warehouse:** DuckDB 1.1+, SQLGlot, SQLParse
- **Metadata & Catalog Lineage:** DataHub Agent Context SDK, GraphQL APIs
- **Frontend Command Center:** Next.js 16, React, Tailwind CSS, TypeScript
- **Testing & Invariants:** Pytest, JUnit XML, Ray-56 Ground Truth Anchors

---

## 6. Video Demo Script (2 Minutes / 6 Scenes)

### Scene 1 (0:00 - 0:20): The Silent Catastrophe
- **Visual:** Executive revenue dashboard showing a normal line (~$28K/day) suddenly surging to $2.74 Million on August 9th. CloudWatch/Datadog infrastructure graph next to it is completely green.
- **Voiceover:** *"In production data engineering, the most dangerous bugs don't crash your servers. Here, our infrastructure is 100% green, yet executive revenue just spiked 82x because an upstream provider quietly switched currency units from dollars to cents."*

### Scene 2 (0:20 - 0:40): OmniHeal Triage & Lineage Traversal
- **Visual:** Terminal running `omniheal triage` or Next.js UI showing the dependency graph traversing `raw_orders` -> `stg_orders` -> `fct_revenue`.
- **Voiceover:** *"Enter OmniHeal. Powered by OmniRush's agentic runtime, OmniHeal ingests the anomaly report and traces upstream dependencies through DuckDB lineage in milliseconds, identifying every potentially impacted downstream asset."*

### Scene 3 (0:40 - 1:05): The Machine Evidence Gate (No Hallucinations)
- **Visual:** Terminal showing hypothesis testing table. Hypotheses for FX staleness eliminated. Quantitative profile showing cloudpay_v2 median order value is exactly 100.0x higher than normal.
- **Voiceover:** *"Unlike generic chat swarms that hallucinate solutions, OmniHeal enforces strict machine evidence gates. An LLM cannot blame a component without quantitative statistical proof. Here, profiling confirms that cloudpay_v2 orders jumped 100x, while other payment gateways remained normal."*

### Scene 4 (1:05 - 1:30): Scoped SQL Repair & 32-Invariant Proof
- **Visual:** Split screen: OmniHeal proposes a scoped SQL patch on `stg_orders.sql`, rebuilds the warehouse, and runs `pytest pipeline/invariants`. All 32 progress bars turn green.
- **Voiceover:** *"OmniHeal synthesizes a scoped SQL repair patch directly at the transformation layer, rebuilds the local DuckDB warehouse, and validates all 32 pipeline invariants. Downstream masking is strictly blocked."*

### Scene 5 (1:30 - 1:50): Reviewable PR & Autonomous Resolution
- **Visual:** GitHub pull request created with clear diff, statistical evidence table, and invariant verification ledger.
- **Voiceover:** *"With all 32 invariants passing, OmniHeal opens a verified GitHub pull request containing full before-and-after metric snapshots and closes the incident with a complete audit trail."*

### Scene 6 (1:50 - 2:00): Zero-Friction Judge Verification
- **Visual:** Terminal executing `python run_judge.py`, printing the ASCII scorecard in 19 seconds.
- **Voiceover:** *"Judges can verify this entire 90-test suite offline right now with a single command: python run_judge.py. Zero API keys, zero cloud dependencies. Real engineering, verifiable proof."*
