# OmniHeal — Acceptance Criteria (ACCEPTANCE_CRITERIA.md)

Numbered user stories mapped 1:1 to automated verification test suites:

| Story ID | Requirement / User Story | Verification Test | Status |
| :--- | :--- | :--- | :--- |
| **AC-01** | Lineage graph traversal correctly discovers source, staging, and marts layers | `tests/test_context_kit.py` | PASS (6/6) |
| **AC-02** | State machine advances in forward-only sequence with sticky terminal stages | `tests/test_engine.py::test_stage_order_forward_only` | PASS |
| **AC-03** | Root cause confirmation rejects ungrounded or contradictory evidence | `tests/test_engine.py::test_confirm_root_cause_*` (11 tests) | PASS |
| **AC-04** | Repairs are strictly restricted to SQL transforms and generate clean unified diffs | `tests/test_engine.py::test_repair_restricted_to_transforms` | PASS |
| **AC-05** | SQL runner enforces strict read-only execution and blocks file exfiltration | `tests/test_engine.py::test_run_sql_*` (2 tests) | PASS |
| **AC-06** | PR publication defaults to false and never breaks verified incident resolution | `tests/test_repair_pr.py` (23 tests) | PASS |
| **AC-07** | Distributed telemetry and tracing no-ops gracefully when Phoenix is absent | `tests/test_tracing.py` (7 tests) | PASS |
| **AC-08** | All 32 semantic data invariants verify clean on healthy warehouse fixture | `pipeline/invariants/test_invariants.py` (32 tests) | PASS (32/32) |
| **AC-09** | Deterministic incident fixture triggers exactly 7 invariant failures | `pipeline/invariants/test_invariants.py` | PASS (7/32 fail) |
| **AC-10** | Zero-friction judge harness completes full 4-stage audit offline in < 25s | `run_judge.py` | PASS (100%) |
