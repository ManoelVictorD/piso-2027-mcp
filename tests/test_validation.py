"""Testes de validação de argumentos (M1) e ausência de dado pessoal."""

from __future__ import annotations

import math

import pytest
from pydantic import ValidationError

from piso_2027_mcp.validation import AnoArgs, CompararArgs, SimularArgs, VigenteArgs


@pytest.mark.parametrize("ano", [2025, 2028, 0, -2026, 9999])
def test_ano_fora_da_base_rejeitado(ano):
    with pytest.raises(ValidationError):
        AnoArgs(ano=ano)


@pytest.mark.parametrize("ano", ["2026", 2026.0, True, None, [2026], {"ano": 2026}])
def test_ano_tipo_errado_rejeitado(ano):
    with pytest.raises(ValidationError):
        AnoArgs(ano=ano)


@pytest.mark.parametrize("campo", ["cpf", "nome", "empresa", "cnpj", "senha", "matricula", "extra"])
def test_campo_extra_e_dado_pessoal_rejeitados(campo):
    with pytest.raises(ValidationError):
        AnoArgs(ano=2026, **{campo: "x"})


@pytest.mark.parametrize("percentual", [0, -5, 100.01, 1000, math.inf, math.nan, "5", True, None, 5.555])
def test_percentual_invalido_rejeitado(percentual):
    with pytest.raises(ValidationError):
        SimularArgs(ano=2026, percentual=percentual)


@pytest.mark.parametrize("percentual", [0.01, 5, 11, 20, 100])
def test_percentual_valido_aceito(percentual):
    assert SimularArgs(ano=2027, percentual=percentual).percentual == percentual


def test_comparar_anos_iguais_rejeitado():
    with pytest.raises(ValidationError):
        CompararArgs(ano_base=2026, ano_alvo=2026)


@pytest.mark.parametrize("data", ["2024-12-31", "2031-01-01", "16/12/2026", "ontem", 20261216])
def test_data_invalida_rejeitada(data):
    with pytest.raises(ValidationError):
        VigenteArgs(data_referencia=data)


def test_data_valida_e_ausente_aceitas():
    assert VigenteArgs().data_referencia is None
    assert VigenteArgs(data_referencia="2027-01-01").data_referencia.isoformat() == "2027-01-01"
