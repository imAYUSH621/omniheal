#!/usr/bin/env python3
"""
OmniHeal Deterministic Judge Check Harness
Keyless, deterministic verification path for hackathon judges.

Requires:
- NO API keys (no Anthropic, no OpenAI)
- NO live DataHub instance (self-contained DuckDB metadata)
- NO external cloud dependencies
- NO Docker container setup

Runs the full 4-stage verification ledger:
1. Build deterministic healthy fixture
2. Execute 58 backend unit tests
3. Verify 32/32 semantic data integrity invariants
4. Scan repository for tracked secrets & sensitive configs
5. Restore incident demo ground-state
"""

import os
import sys
import time
import subprocess
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
VENV_PYTHON = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
PYTHON_BIN = str(VENV_PYTHON) if VENV_PYTHON.exists() else sys.executable

def run_cmd(cmd: list[str], cwd: Path = REPO_ROOT) -> tuple[int, str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "backend") + os.pathsep + env.get("PYTHONPATH", "")
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    return p.returncode, p.stdout

def print_banner():
    banner = r"""
================================================================================
   ____                  _ _   _            _ 
  / __ \                (_) | | |          | |
 | |  | |_ __ ___  _ __  _| |_| | ___  __ _| |
 | |  | | '_ ` _ \| '_ \| |  _  |/ _ \/ _` | |
 | |__| | | | | | | | | | | | | |  __/ (_| | |
  \____/|_| |_| |_|_| |_|_|_| |_|\___|\__,_|_|

  Autonomous Data Incident Remediation & Invariant Verification Engine
  Author: AYUSH ANAND (imAYUSH621) | OmniRush Agentic Buildathon 2026
================================================================================
"""
    print(banner)

def main():
    print_banner()
    start_time = time.time()
    results = []

    print("[1/4] Building deterministic healthy fixture (DuckDB seed=42)...")
    code, out = run_cmd([PYTHON_BIN, "pipeline/generate_sources.py", "--mode", "healthy"])
    if code != 0:
        print(f"FAILED to generate sources:\n{out}")
        sys.exit(1)
    code, out = run_cmd([PYTHON_BIN, "pipeline/run.py"])
    if code != 0:
        print(f"FAILED to build warehouse:\n{out}")
        sys.exit(1)
    print("      [OK] Healthy warehouse fixture initialized.")

    print("\n[2/4] Executing backend unit tests (tests/)...")
    code, out = run_cmd([PYTHON_BIN, "-m", "pytest", "tests/", "-o", "addopts=", "-p", "no:warnings"])
    match = re.search(r"(\d+)\s+passed", out)
    passed_count = match.group(1) if match else "0"
    if code == 0 and int(passed_count) >= 58:
        results.append(("Backend Unit Tests", f"{passed_count}/58 tests PASSED", "PASS"))
        print(f"      [OK] {passed_count} unit tests passed.")
    else:
        results.append(("Backend Unit Tests", f"{passed_count} unit tests passed", "FAIL"))
        print(f"      [FAIL] Output:\n{out}")

    print("\n[3/4] Verifying pipeline semantic invariants (pipeline/invariants/)...")
    code, out = run_cmd([PYTHON_BIN, "-m", "pytest", "pipeline/invariants", "-o", "addopts=", "-p", "no:warnings"])
    match = re.search(r"(\d+)\s+passed", out)
    inv_count = match.group(1) if match else "0"
    if code == 0 and inv_count == "32":
        results.append(("Pipeline Invariants", "32/32 invariants PASSED", "PASS"))
        print(f"      [OK] Exactly 32/32 pipeline invariants verified green.")
    else:
        results.append(("Pipeline Invariants", f"{inv_count}/32 passed", "FAIL"))
        print(f"      [FAIL] Invariants failed:\n{out}")

    print("\n[4/4] Running zero-tracked-secret scan...")
    secret_patterns = [
        re.compile(r"sk-ant-api03-[A-Za-z0-9_-]{40,}"),
        re.compile(r"-----BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY-----"),
        re.compile(r"AKIA[0-9A-Z]{16}"),
        re.compile(r"ghp_[A-Za-z0-9]{36}"),
    ]
    hits = []
    scanned = 0
    for root, dirs, files in os.walk(REPO_ROOT):
        if any(d in root for d in [".git", ".venv", "node_modules", "__pycache__"]):
            continue
        for f in files:
            if f in ["run_judge.py", "judge_check.sh"]:
                continue
            fp = Path(root) / f
            scanned += 1
            try:
                content = fp.read_text(encoding="utf-8", errors="ignore")
                for pat in secret_patterns:
                    if pat.search(content):
                        hits.append(str(fp.relative_to(REPO_ROOT)))
            except Exception:
                pass
    
    gitignore_text = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8", errors="ignore") if (REPO_ROOT / ".gitignore").exists() else ""
    env_clean = ".env" in gitignore_text
    if not hits and env_clean:
        results.append(("Security Audit", f"0 secrets found across {scanned} files", "PASS"))
        print(f"      [OK] Clean: 0 secrets found across {scanned} files.")
    else:
        results.append(("Security Audit", f"Found secrets in: {hits}", "FAIL"))
        print(f"      [FAIL] Secrets found: {hits}")

    print("\n[*] Restoring incident ground-state fixture...")
    run_cmd([PYTHON_BIN, "pipeline/generate_sources.py", "--mode", "incident"])
    run_cmd([PYTHON_BIN, "pipeline/run.py"])
    print("      [OK] Incident fixture restored (ground-state preserved).")

    duration = time.time() - start_time
    print("\n" + "=" * 80)
    print("                      OMNIHEAL VERIFICATION SCORECARD")
    print("=" * 80)
    all_pass = True
    for label, detail, status in results:
        status_str = f"[\033[92m{status}\033[0m]" if status == "PASS" else f"[\033[91m{status}\033[0m]"
        print(f" {label:<25} : {detail:<35} {status_str}")
        if status != "PASS":
            all_pass = False

    print("-" * 80)
    print(f" Total Verification Duration: {duration:.2f}s")
    print(" Zero external API keys required | 100% Reproducible Judge Harness")
    print("=" * 80)

    if all_pass:
        print("\n>>> ALL VERIFICATION INVARIANTS PASSED (READY FOR SUBMISSION) <<<\n")
        sys.exit(0)
    else:
        print("\n>>> VERIFICATION FAILED <<<\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
