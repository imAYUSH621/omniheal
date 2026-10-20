# OmniHeal — Invariant Protection Ledger (INVARIANTS.md)

Non-negotiable negative constraints that OmniHeal enforces across its lifecycle:

## 1. Machine-Enforced Evidence Gate (Anti-Hallucination)
- **Invariant INV-01:** `confirm_root_cause` MUST be rejected if no quantitative evidence (`profile` or `baseline_comparison`) is provided.
- **Invariant INV-02:** `confirm_root_cause` MUST be rejected if the cited evidence does not reference the blamed column and asset name.
- **Invariant INV-03:** `confirm_root_cause` MUST be rejected if the cited numbers contradict the claim (i.e., cited statistics fall within normal baseline bounds `[1/3.0, 3.0]`).
- **Invariant INV-04:** `declare_no_incident` MUST be rejected if any cited evidence item contains anomalous metrics.

## 2. Scoped & Constrained Repair Safety
- **Invariant INV-05:** Repair patches are strictly restricted to SQL transform files (`pipeline/transforms/*.sql`). Writes to arbitrary source files (`backend/`, `tests/`, `config/`) are categorically rejected.
- **Invariant INV-06:** Repairs cannot be proposed until a root cause has been successfully confirmed.
- **Invariant INV-07:** Repairs must land on the root-cause asset's transform or its immediate downstream transform (if the asset is a raw source). Multi-hop downstream masking is blocked.
- **Invariant INV-08:** SQL execution in discovery tools is strictly READ-ONLY. Mutating queries (`DROP`, `INSERT`, `UPDATE`, `ALTER`, `DELETE`) or chained queries are rejected.

## 3. Determinism & Zero-Leakage Ground State
- **Invariant INV-09:** Demo data synthesis is byte-identical across runs (fixed seed `42`, anchored date `2026-08-09`, zero wall-clock dependency).
- **Invariant INV-10:** No incident leakage in prompts or metadata: neither the system prompt nor metadata docs may mention `cloudpay_v2` or `cents-to-dollars`. The agent must discover the anomaly purely from data profiling.
- **Invariant INV-11:** Keyless judge verification: `run_judge.py` must run offline with zero cloud tokens, validating 58/58 backend tests and 32/32 invariants.
