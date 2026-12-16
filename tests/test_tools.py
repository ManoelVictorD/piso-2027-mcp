"""Testes das tools, da base versionada e da invariante projeção ≠ decreto."""

from __future__ import annotations

import copy
import json
from datetime import date

import pytest

from piso_2027_mcp import tools as t
from piso_2027_mcp.rate_limit import LIMITER
from piso_2027_mcp.snapshot import (
    SnapshotStore,
    calcular_efeitos,
    comparar,
    formatar_brl,
    simular_percentual,
    validar_snapshot,
    vigente_na_data,
)
from piso_2027_mcp.validation import AnoArgs, CompararArgs, SimularArgs, VigenteArgs


@pytest.fixture(autouse=True)
def _limpar_rate_limit():
    LIMITER.reset()
    yield
    LIMITER.reset()


def _json(texto: str) -> dict:
    assert texto.startswith("[DADOS DO PISO SALARIAL")
    return json.loads(texto.split("\n", 1)[1])


def test_base_valida_e_versao():
    store = SnapshotStore()
    assert validar_snapshot(store.dados) == []
    assert store.dados["versao"] == "2026.12.16"
    assert store.anos_disponiveis() == [2026, 2027]


def test_2026_vigente_oficial():
    registro = SnapshotStore().ano(2026)
    assert registro["valor_centavos"] == 162100
    assert registro["status"] == "vigente" and registro["oficial"] is True
    assert registro["decreto_pendente"] is False


def test_invariante_2027_projetado_nunca_oficial():
    registro = SnapshotStore().ano(2027)
    assert registro["valor_centavos"] == 174300
    assert registro["status"] == "projetado"
    assert registro["oficial"] is False and registro["decreto_pendente"] is True


@pytest.mark.parametrize("status", ["vigente", "decretado"])
def test_invariante_rejeita_2027_como_oficial(status):
    dados = copy.deepcopy(SnapshotStore().dados)
    dados["anos"][1]["status"] = status
    dados["anos"][1]["oficial"] = True
    assert any("INVARIANTE" in p for p in validar_snapshot(dados))


def test_invariante_rejeita_projetado_oficial():
    dados = copy.deepcopy(SnapshotStore().dados)
    dados["anos"][1]["oficial"] = True
    assert any("INVARIANTE" in p for p in validar_snapshot(dados))


def test_invariante_rejeita_formula_oficial():
    dados = copy.deepcopy(SnapshotStore().dados)
    dados["formula"]["oficial"] = True
    assert any("INVARIANTE" in p for p in validar_snapshot(dados))


def test_formula_inpc_489():
    formula = SnapshotStore().dados["formula"]
    assert formula["inpc_percentual"] == 4.89
    assert formula["valor_base_centavos"] == 162100
    assert formula["valor_projetado_centavos"] == 174300
    assert formula["status_resultado"] == "projetado"


@pytest.mark.parametrize(
    ("ano", "esperado"),
    [
        (
            2026,
            {
                "piso-inss-bpc": 162100,
                "das-mei-inss-5": 8105,
                "carne-11": 17831,
                "carne-20": 32420,
                "valor-hora-210": 772,
            },
        ),
        (
            2027,
            {
                "piso-inss-bpc": 174300,
                "das-mei-inss-5": 8715,
                "carne-11": 19173,
                "carne-20": 34860,
                "valor-hora-210": 830,
            },
        ),
    ],
)
def test_efeitos_valores_exatos(ano, esperado):
    efeitos = {e["id"]: e for e in calcular_efeitos(SnapshotStore(), ano)["efeitos"]}
    for chave, centavos in esperado.items():
        assert efeitos[chave]["valor_centavos"] == centavos, chave
    assert efeitos["parcela-minima-seguro-desemprego"]["valor_centavos"] == efeitos["piso-inss-bpc"]["valor_centavos"]
    assert efeitos["abono-salarial-referencia"]["valor_centavos"] == efeitos["piso-inss-bpc"]["valor_centavos"]


def test_efeitos_2027_herdam_projetado():
    for efeito in calcular_efeitos(SnapshotStore(), 2027)["efeitos"]:
        assert efeito["status_herdado"] == "projetado"
        assert efeito["oficial"] is False and efeito["decreto_pendente"] is True


def test_efeitos_2026_herdam_vigente():
    for efeito in calcular_efeitos(SnapshotStore(), 2026)["efeitos"]:
        assert efeito["status_herdado"] == "vigente" and efeito["oficial"] is True


def test_das_mei_sobe_de_8105_para_8715():
    comp = comparar(SnapshotStore(), 2026, 2027)
    das = next(e for e in comp["efeitos"] if e["id"] == "das-mei-inss-5")
    assert das["valor_base"] == "R$ 81,05" and das["valor_alvo"] == "R$ 87,15"
    assert comp["diferenca"] == "R$ 122,00" and comp["alvo_e_projecao"] is True
    assert comp["variacao_percentual"] == 7.53


def test_comparar_inverso():
    comp = comparar(SnapshotStore(), 2027, 2026)
    assert comp["diferenca_centavos"] == -12200 and comp["alvo_e_projecao"] is False


def test_vigente_em_2026():
    resultado = vigente_na_data(SnapshotStore(), date(2026, 12, 16))
    assert resultado["vigente_na_base"]["ano"] == 2026
    assert "alerta" not in resultado
    assert resultado["projecao_2027"]["status"] == "projetado"


def test_vigente_em_2027_alerta_base_sem_decreto():
    resultado = vigente_na_data(SnapshotStore(), date(2027, 1, 5))
    assert resultado["vigente_na_base"]["ano"] == 2026
    assert "PROJETADO" in resultado["alerta"]


@pytest.mark.parametrize(("percentual", "centavos"), [(5, 8105), (11, 17831), (20, 32420), (100, 162100), (7.5, 12158)])
def test_simular_percentual_2026(percentual, centavos):
    assert simular_percentual(SnapshotStore(), 2026, percentual)["valor_centavos"] == centavos


def test_simular_2027_herda_projetado():
    resultado = simular_percentual(SnapshotStore(), 2027, 5)
    assert resultado["valor"] == "R$ 87,15" and resultado["oficial"] is False


@pytest.mark.parametrize(
    ("centavos", "texto"),
    [(162100, "R$ 1.621,00"), (174300, "R$ 1.743,00"), (8105, "R$ 81,05"), (772, "R$ 7,72"), (0, "R$ 0,00")],
)
def test_formatar_brl(centavos, texto):
    assert formatar_brl(centavos) == texto


def test_tool_por_ano_traz_fonte_data_versao():
    dados = _json(t.piso_por_ano(AnoArgs(ano=2027)))
    assert dados["versao_base"] == "2026.12.16"
    assert dados["fonte_data"] == "2026-12-14" and dados["fonte_nome"]
    assert dados["piso"]["status"] == "projetado" and dados["piso"]["oficial"] is False
    assert "decreto pendente" in dados["aviso"]


def test_tool_projecao_e_formula():
    projecao = _json(t.piso_projecao_2027())
    assert projecao["projecao"]["valor"] == "R$ 1.743,00"
    assert len(projecao["efeitos_projetados"]) == 7
    formula = _json(t.piso_formula())
    assert formula["formula"]["inpc_percentual"] == 4.89


def test_tool_efeitos_comparar_simular_vigente_info():
    assert len(_json(t.piso_efeitos(AnoArgs(ano=2026)))["efeitos"]) == 7
    assert _json(t.piso_comparar(CompararArgs()))["diferenca"] == "R$ 122,00"
    assert _json(t.piso_simular_percentual(SimularArgs(ano=2027, percentual=11)))["valor"] == "R$ 191,73"
    vigente = _json(t.piso_vigente(VigenteArgs(data_referencia=date(2026, 12, 16))))
    assert vigente["vigente_na_base"]["valor"] == "R$ 1.621,00"
    info = _json(t.piso_base_info())
    assert info["versao"] == "2026.12.16" and "PROJETADO" in info["invariante"]
