"""Exporta ou valida o contrato OpenAPI da apps/api em packages/api-contracts/openapi.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from nicecar_api.main import app


def main() -> int:
    parser = argparse.ArgumentParser(description="Exporta/valida OpenAPI da Nice Car API")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Falha se packages/api-contracts/openapi.json estiver desatualizado.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    target = repo_root / "packages" / "api-contracts" / "openapi.json"
    rendered = json.dumps(app.openapi(), indent=2, ensure_ascii=False, sort_keys=True) + "\n"

    if args.check:
        if not target.exists():
            print(f"OPENAPI: ausente ({target.relative_to(repo_root)})")
            return 1
        current = target.read_text(encoding="utf-8")
        if current != rendered:
            print(
                "OPENAPI: contrato desatualizado. "
                "Rode 'uv run python scripts/export-openapi.py' para atualizar."
            )
            return 1
        print("OPENAPI: OK (contrato sincronizado com apps/api)")
        return 0

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    print(f"OPENAPI: exportado para {target.relative_to(repo_root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
