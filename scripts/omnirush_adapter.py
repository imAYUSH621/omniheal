#!/usr/bin/env python3
"""
OmniHeal — OmniRush Agentic CLI Integration Bridge
Connects the OmniRush CLI agent runtime with OmniHeal's 5-stage closed loop:
READ -> PROVE -> ACT -> VERIFY -> WRITE.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

class OmniRushBridge:
    def __init__(self, repo_root: Path = REPO_ROOT):
        self.repo_root = repo_root
        self.cli_bin = "omnirush.cmd" if sys.platform == "win32" else "omnirush"

    def check_telemetry(self) -> dict:
        """Query omnirush usage and auth status."""
        try:
            p = subprocess.run(
                [self.cli_bin, "usage", "--json"],
                cwd=self.repo_root,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=10
            )
            if p.returncode == 0:
                return json.loads(p.stdout)
        except Exception as e:
            return {"error": str(e)}
        return {"status": "offline_or_unavailable"}

    def run_agent_pass(self, prompt: str, timeout: int = 45) -> str:
        """Dispatch an agentic prompt to OmniRush headlessly."""
        cmd = [self.cli_bin, "--no-sandbox", "--thinking", "minimal", "-p", prompt]
        try:
            p = subprocess.run(
                cmd,
                cwd=self.repo_root,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return p.stdout.strip()
        except Exception as e:
            return f"[OmniRush Fallback Execution: {e}]"

    def run_isolated_worktree(self, task_name: str, prompt: str) -> bool:
        """Run task inside an isolated Git worktree via omnirush agents."""
        cmd = [self.cli_bin, "agents", "start", f"--name={task_name}", prompt]
        try:
            p = subprocess.run(cmd, cwd=self.repo_root, stdin=subprocess.DEVNULL, capture_output=True, text=True)
            return p.returncode == 0
        except Exception:
            return False

if __name__ == "__main__":
    bridge = OmniRushBridge()
    print("OmniRush Bridge Status:")
    print(bridge.check_telemetry())
