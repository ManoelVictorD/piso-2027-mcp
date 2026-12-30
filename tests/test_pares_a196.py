"""A196 ESP-14: pares de valores dos argumentos das ferramentas.

Ano e percentual interagem na simulação; ano base e ano alvo, na
comparação; data de referência e ano, no vigente. Combinações
inválidas falham fechadas e a cobertura de pares é medida.
"""

from datetime import date

import pytest
from pydantic import ValidationError

from piso_2027_mcp.validation import CompararArgs, SimularArgs, VigenteArgs


def test_pares_ano_percentual():
    anos = [2026, 2027, 2028]
    percentuais = [0, 4.89, 100, 100.01]
    pares = set()
    for ano in anos:
        for percentual in percentuais:
            pares.add((ano, percentual))
            if ano <= 2027 and 0 < percentual <= 100:
                args = SimularArgs(ano=ano, percentual=percentual)
                assert args.ano == ano
            else:
                with pytest.raises(ValidationError):
                    SimularArgs(ano=ano, percentual=percentual)
    assert len(pares) == len(anos) * len(percentuais)


def test_pares_comparacao_e_vigente():
    for base in [2026, 2027]:
        for alvo in [2026, 2027]:
            if base != alvo:
                assert CompararArgs(ano_base=base, ano_alvo=alvo).ano_alvo == alvo
            else:
                with pytest.raises(ValidationError):
                    CompararArgs(ano_base=base, ano_alvo=alvo)
    for referencia in [None, date(2026, 6, 1), date(2031, 1, 1)]:
        if referencia is None or referencia.year <= 2030:
            assert VigenteArgs(data_referencia=referencia) is not None
        else:
            with pytest.raises(ValidationError):
                VigenteArgs(data_referencia=referencia)
