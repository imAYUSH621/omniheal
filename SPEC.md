# OmniHeal — Technical Specification (SPEC.md)

**Project:** OmniHeal — Autonomous Data Incident Remediation & Invariant Verifier  
**Author:** AYUSH ANAND (`imAYUSH621` / `2023ugec092@nitjsr.ac.in`)  
**Hackathon Target:** OmniRush Agentic Buildathon 2026 (Unstop)  
**Standard:** Ray-56 Production Grade Standard  

---

## 1. Executive Summary & Problem Statement
Modern automated data pipelines frequently suffer from "silent semantic corruption"—incidents where:
- Infrastructure stays completely green (no crashing pods, no memory leaks, valid network ports).
- Downstream business KPIs and executive revenue calculations suffer catastrophic deviations (e.g., an 80x–100x artificial surge due to a currency conversion unit mismatch from an upstream payment provider).
- Human SREs spend hours combing through lineage graphs, staging tables, and SQL transforms.

**OmniHeal** is an autonomous incident response, root-cause isolation, and self-healing engine integrated with the **OmniRush CLI** agent ecosystem. It executes a deterministic **READ → PROVE → ACT → VERIFY → WRITE** closed loop:
1. Traces the semantic anomaly across the data lineage graph.
2. Formulates competing hypotheses and eliminates them with quantitative statistical evidence.
3. Passes root-cause candidates through a strict, machine-enforced evidence gate.
4. Proposes and applies a minimal, scoped SQL repair patch on the affected transform.
5. Rebuilds the warehouse and runs a 32-test invariant suite to verify recovery before human sign-off.

---

## 2. Core Architecture

```
                  ┌──────────────────────────────────────────────┐
                  │    Reported Metric Surge (80x-100x Revenue)  │
                  └───────────────────────┬──────────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────┐
                         │   OmniHeal Lineage Traversal    │
                         │    (DuckDB + Data Catalog)      │
                         └────────────────┬────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────┐
                         │    Machine Evidence Gate        │
                         │ (Statistical Profiling & Proof) │
                         └────────────────┬────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────┐
                         │    Scoped SQL Transform Repair  │
                         │    (staging.stg_orders.sql)     │
                         └────────────────┬────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────┐
                         │  32/32 Pipeline Invariants Run  │
                         │    (Zero Regression Proof)      │
                         └────────────────┬────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────┐
                         │ Verified PR & Incident Closure  │
                         └─────────────────────────────────┘
```

---

## 3. Explicit Non-Goals
1. **No Unbounded Agent Loops:** OmniHeal never executes free-form, unverified shell commands. All operations occur in guarded sandbox worktrees.
2. **No Hallucinated Citations:** Root-cause confirmation strictly requires machine-checked quantitative evidence (`profile` or `baseline_comparison`). Free-typed LLM claims are rejected.
3. **No Downstream Masking:** Repairs must land on the diagnosed transform or immediate downstream transform of a raw source; compensating downstream in reporting marts is forbidden.
4. **No Mandatory Cloud/API Lock-in:** The entire system, benchmark suite, and judge verification harness execute 100% locally offline with zero API keys required.
