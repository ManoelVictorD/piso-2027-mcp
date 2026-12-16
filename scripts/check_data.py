#!/usr/bin/env python3
"""Valida a base (esquema, fonte, invariante projeção ≠ decreto, meta)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from piso_2027_mcp.snapshot import validar_snapshot  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida a base do piso-2027-mcp.")
    parser.add_argument("--data-dir", default="data")
    args = parser.parse_args()
    data_dir = Path(args.data_dir)
    try:
        dados = json.loads((data_dir / "snapshot.json").read_text(encoding="utf-8"))
        meta = json.loads((data_dir / "snapshot.meta.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"ERRO: {e}")
        return 1
    problemas = validar_snapshot(dados)
    if meta.get("versao") != dados.get("versao"):
        problemas.append("versão divergente entre snapshot e meta")
    if meta.get("total_anos") != len(dados.get("anos", [])):
        problemas.append("meta.total_anos diverge")
    if meta.get("total_efeitos") != len(dados.get("efeitos", [])):
        problemas.append("meta.total_efeitos diverge")
    if problemas:
        print(f"base INVÁLIDA ({len(problemas)} problema(s)):")
        for p in problemas:
            print(f"  - {p}")
        return 1
    print(f"base OK: versão {dados['versao']}, {len(dados['anos'])} anos, {len(dados['efeitos'])} efeitos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
