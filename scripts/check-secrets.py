"""Verifica arquivos proibidos e padrões óbvios de segredos no repositório Git."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

FORBIDDEN_EXACT = {
    ".env",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".mcp.json",
    "opencode.json",
}

FORBIDDEN_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".jks")

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("GitHub Token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("Stripe Live Key", re.compile(r"\bsk_live_[0-9a-zA-Z]{16,}\b")),
]


def tracked_and_untracked_files(repo_root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
        check=True,
    )
    return [repo_root / line.strip() for line in result.stdout.splitlines() if line.strip()]


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    errors: list[str] = []

    for path in tracked_and_untracked_files(repo_root):
        if not path.is_file():
            continue
        rel = path.relative_to(repo_root).as_posix()
        name = path.name

        if name in FORBIDDEN_EXACT or (name.startswith(".env.") and name != ".env.example"):
            errors.append(f"Arquivo proibido detectado: {rel}")
            continue

        if name.endswith(FORBIDDEN_SUFFIXES):
            errors.append(f"Arquivo de chave/certificado proibido: {rel}")
            continue

        if rel.startswith(("pnpm-lock.yaml", "uv.lock")):
            continue

        try:
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for label, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"Possível segredo ({label}) detectado em: {rel}")

    if errors:
        print("CHECK-SECRETS: FALHOU")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("CHECK-SECRETS: OK (nenhum segredo ou arquivo proibido encontrado)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
