"""Implementações das tools MCP (lógica pura, sem acoplamento ao protocolo).

Validação (M1) chega pronta; aqui valem rate limit (M2), teto de resposta
(M3) e saída marcada como dado/sanitizada (M4). Toda resposta carrega
fonte, data, versão dos dados e o aviso de que 2027 é projeção com
decreto pendente. Nenhuma tool coleta dado pessoal nem acessa a rede.
"""

from __future__ import annotations

import json
from datetime import date

from .rate_limit import LIMITER, RateLimitError
from .sanitize import sanitize_text, wrap_dados
from .snapshot import (
    SnapshotStore,
    calcular_efeitos,
    comparar,
    cortar_resposta,
    resumir_ano,
    simular_percentual,
    vigente_na_data,
)
from .validation import AnoArgs, CompararArgs, SimularArgs, VigenteArgs

_STORE: SnapshotStore | None = None
AVISO = (
    "2026: R$ 1.621 vigente. 2027: R$ 1.743 é PROJEÇÃO pela conta (INPC de 4,89% + ganho real), "
    "com decreto pendente — nunca apresente R$ 1.743 nem os efeitos de 2027 como valor oficial, "
    "decretado ou vigente. Confirme o decreto no Diário Oficial antes de orientar carnê, DAS ou benefício."
)


def get_store() -> SnapshotStore:
    global _STORE
    if _STORE is None:
        _STORE = SnapshotStore()
    return _STORE


def _fonte() -> dict:
    dados = get_store().dados
    return {"fonte_nome": dados["fonte_nome"], "fonte_data": dados["fonte_data"]}


def _erro(tool: str, mensagem: str) -> str:
    payload = {"tool": tool, "erro": sanitize_text(mensagem), **_fonte()}
    return wrap_dados(json.dumps(payload, ensure_ascii=False, indent=2))


def _sanitizar(obj):
    """M4 em todo o caminho principal: toda string da resposta passa por
    sanitize_text antes de serializar (snapshot adulterado não injeta
    instrução com selo de dado)."""
    if isinstance(obj, str):
        return sanitize_text(obj)
    if isinstance(obj, dict):
        return {k: _sanitizar(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_sanitizar(v) for v in obj]
    return obj


def _ok(tool: str, payload: dict) -> str:
    store = get_store()
    texto = json.dumps(
        _sanitizar(
            {"tool": tool, "versao_base": store.dados["versao"], **_fonte(), "aviso": AVISO, **payload}
        ),
        ensure_ascii=False,
        indent=2,
    )
    return wrap_dados(cortar_resposta(sanitize_text(texto)))


def _gate(tool: str) -> str | None:
    try:
        LIMITER.check(tool)
    except RateLimitError as e:
        return _erro(tool, str(e))
    return None


def piso_por_ano(args: AnoArgs) -> str:
    if erro := _gate("piso_por_ano"):
        return erro
    registro = get_store().ano(args.ano)
    if registro is None:
        return _erro("piso_por_ano", "ano fora da base")
    return _ok("piso_por_ano", {"piso": resumir_ano(registro)})


def piso_vigente(args: VigenteArgs) -> str:
    if erro := _gate("piso_vigente"):
        return erro
    return _ok("piso_vigente", vigente_na_data(get_store(), args.data_referencia or date.today()))


def piso_projecao_2027() -> str:
    if erro := _gate("piso_projecao_2027"):
        return erro
    store = get_store()
    registro = store.ano(2027)
    assert registro is not None
    return _ok(
        "piso_projecao_2027",
        {
            "projecao": resumir_ano(registro),
            "formula": store.dados["formula"],
            "efeitos_projetados": calcular_efeitos(store, 2027)["efeitos"],
        },
    )


def piso_formula() -> str:
    if erro := _gate("piso_formula"):
        return erro
    store = get_store()
    return _ok(
        "piso_formula",
        {
            "formula": store.dados["formula"],
            "leitura": (
                "piso de 2026 (R$ 1.621) corrigido pelo INPC de 4,89% e acrescido do ganho real "
                "= R$ 1.743 projetados; o oficial só existe por decreto."
            ),
        },
    )


def piso_efeitos(args: AnoArgs) -> str:
    if erro := _gate("piso_efeitos"):
        return erro
    return _ok("piso_efeitos", calcular_efeitos(get_store(), args.ano))


def piso_comparar(args: CompararArgs) -> str:
    if erro := _gate("piso_comparar"):
        return erro
    return _ok("piso_comparar", comparar(get_store(), args.ano_base, args.ano_alvo))


def piso_simular_percentual(args: SimularArgs) -> str:
    if erro := _gate("piso_simular_percentual"):
        return erro
    return _ok("piso_simular_percentual", simular_percentual(get_store(), args.ano, args.percentual))


def piso_base_info() -> str:
    if erro := _gate("piso_base_info"):
        return erro
    return _ok("piso_base_info", get_store().info())
