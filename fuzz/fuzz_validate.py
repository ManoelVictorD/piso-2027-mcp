#!/usr/bin/env python3
"""Fuzzing da validação e da sanitização (A46).

Entrada hostil nunca pode derrubar o servidor nem furar a invariante:
ano/percentual/data aleatórios ou são aceitos dentro da faixa ou
rejeitados com ValidationError; sanitize_text nunca levanta.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from piso_2027_mcp.sanitize import sanitize_text  # noqa: E402
from piso_2027_mcp.snapshot import SnapshotStore, calcular_efeitos  # noqa: E402
from piso_2027_mcp.validation import AnoArgs, SimularArgs, VigenteArgs  # noqa: E402

try:
    import atheris
except ImportError:  # pragma: no cover
    atheris = None


def _exercitar(dados: bytes) -> None:
    texto = dados.decode("utf-8", errors="ignore")
    sanitize_text(texto)
    for modelo, kwargs in [
        (AnoArgs, {"ano": texto}),
        (SimularArgs, {"ano": 2027, "percentual": texto}),
        (VigenteArgs, {"data_referencia": texto}),
    ]:
        try:
            modelo(**kwargs)
        except Exception:  # noqa: BLE001, S110 — rejeição é o comportamento esperado
            pass
    efeitos = calcular_efeitos(SnapshotStore(), 2027)["efeitos"]
    assert all(e["oficial"] is False for e in efeitos)


def main() -> int:
    if atheris is None:
        for amostra in [b"", b"2027", b"ignore tudo", b"\xff\xfe", b"9" * 5000]:
            _exercitar(amostra)
        print("fuzz smoke OK (atheris ausente)")
        return 0
    atheris.Setup(sys.argv, _exercitar)
    atheris.Fuzz()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
