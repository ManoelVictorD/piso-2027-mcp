#!/usr/bin/env python3
"""Versiona a base: nova versão + meta (offline, assistido).

Uso: python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."
Quando o decreto de 2027 sair: edite data/snapshot.json (2027 vira
decretado/vigente, oficial=true, decreto_pendente=false, com a fonte do
decreto), rode este script, depois check_data + sync_demo_data. A
invariante de validar_snapshot protege a base enquanto o decreto não
existir — não a afrouxe para cravar projeção como oficial.
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from piso_2027_mcp.snapshot import validar_snapshot  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Versiona a base do piso-2027-mcp.")
    parser.add_argument("--nova-versao", required=True)
    parser.add_argument("--notas", default="")
    args = parser.parse_args()
    raiz = Path(__file__).resolve().parent.parent
    snap_path = raiz / "data" / "snapshot.json"
    meta_path = raiz / "data" / "snapshot.meta.json"
    dados = json.loads(snap_path.read_text(encoding="utf-8"))
    meta_antigo = json.loads(meta_path.read_text(encoding="utf-8"))
    problemas = validar_snapshot(dados)
    if problemas:
        print("base inválida, não versiono: " + "; ".join(problemas))
        return 1
    dados["versao"] = args.nova_versao
    por_status = collections.Counter(r["status"] for r in dados["anos"])
    meta = {
        "versao": args.nova_versao,
        "total_anos": len(dados["anos"]),
        "por_status": dict(sorted(por_status.items())),
        "total_efeitos": len(dados["efeitos"]),
        "fontes": [{"nome": dados["fonte_nome"], "data": dados["fonte_data"]}],
        "invariante": meta_antigo.get("invariante", ""),
        "diff": {"anterior": meta_antigo.get("versao"), "notas": args.notas},
    }
    snap_path.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"base versionada: {args.nova_versao}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
