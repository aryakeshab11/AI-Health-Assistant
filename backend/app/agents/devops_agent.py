from __future__ import annotations

import os
import subprocess
from pathlib import Path

from openai import OpenAI

DEVOPS_SYSTEM_INSTRUCTION = """You are a read-only DevOps support assistant.
Diagnose build, dependency, Docker, CI/CD, environment, and Git workflow issues.
Never run destructive commands, exfiltrate secrets, or modify files.
Return a concise risk assessment and actionable recommendations.
"""


def _run_git_status() -> str:
    try:
        status = subprocess.run(
            ["git", "status", "--short", "--branch"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        ).stdout.strip()
        log = subprocess.run(
            ["git", "log", "-n", "5", "--oneline"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        ).stdout.strip()
        return f"Git Status:\n{status or 'clean'}\n\nRecent Commits:\n{log or 'no commits'}"
    except (subprocess.SubprocessError, OSError) as exc:
        return f"Unable to read git state: {exc}"


def run_devops_agent(prompt: str, model: str = "gpt-4o-mini") -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY is not configured. " + _run_git_status()

    git_context = _run_git_status()
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": DEVOPS_SYSTEM_INSTRUCTION},
            {"role": "user", "content": f"Repository context:\n{git_context}\n\nRequest:\n{prompt}"},
        ],
        temperature=0.2,
        max_tokens=700,
    )
    content = response.choices[0].message.content
    return content.strip() if content else "The DevOps assistant returned no response."
