"""Validação de entrada de cada tool (baseline M1).

Nenhum argumento chega à lógica sem Pydantic, com ``extra="forbid"``:
campo desconhecido (inclusive qualquer tentativa de mandar dado pessoal
como CPF/nome/empresa) é rejeitado. Só ano, data e percentual entram.
"""

from __future__ import annotations

import math
from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

ANO_MIN, ANO_MAX = 2026, 2027


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


def _ano_valido(v: object) -> int:
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError("ano deve ser inteiro (2026 ou 2027 nesta base)")
    if not ANO_MIN <= v <= ANO_MAX:
        raise ValueError("ano fora da base versionada (2026 vigente, 2027 projetado)")
    return v


class AnoArgs(_Base):
    ano: int

    @field_validator("ano", mode="before")
    @classmethod
    def _ano(cls, v: object) -> int:
        return _ano_valido(v)


class VigenteArgs(_Base):
    data_referencia: date | None = None

    @field_validator("data_referencia")
    @classmethod
    def _data(cls, v: date | None) -> date | None:
        if v is not None and not date(2025, 1, 1) <= v <= date(2030, 12, 31):
            raise ValueError("data fora da faixa 2025–2030")
        return v


class CompararArgs(_Base):
    ano_base: int = 2026
    ano_alvo: int = 2027

    @field_validator("ano_base", "ano_alvo", mode="before")
    @classmethod
    def _anos(cls, v: object) -> int:
        return _ano_valido(v)

    @model_validator(mode="after")
    def _distintos(self) -> CompararArgs:
        if self.ano_base == self.ano_alvo:
            raise ValueError("ano_base e ano_alvo devem ser diferentes")
        return self


class SimularArgs(_Base):
    ano: int
    percentual: float = Field(gt=0, le=100)

    @field_validator("ano", mode="before")
    @classmethod
    def _ano(cls, v: object) -> int:
        return _ano_valido(v)

    @field_validator("percentual", mode="before")
    @classmethod
    def _percentual(cls, v: object) -> float:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError("percentual deve ser número")
        numero = float(v)
        if not math.isfinite(numero):
            raise ValueError("percentual deve ser finito")
        if round(numero, 2) != numero:
            raise ValueError("percentual com no máximo 2 casas decimais")
        return numero
