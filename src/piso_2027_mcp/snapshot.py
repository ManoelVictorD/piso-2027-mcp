"""Base versionada do piso salarial e cálculo da cadeia de efeitos.

Invariante central: 2027 (R$ 1.743) é PROJETADO pela conta (INPC de 4,89%
+ ganho real), com decreto pendente — nunca oficial, decretado ou vigente.
``validar_snapshot`` falha se a base quebrar isso; todo efeito herda o
status do ano. Dinheiro em centavos inteiros; Decimal half-up.
"""

from __future__ import annotations

import json
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from .sanitize import sanitize_text

STATUS_VALIDOS = {"vigente", "projetado", "decretado"}
# Esquema fechado: campo extra em qualquer nível reprova a base (snapshot
# adulterado não carrega instrução escondida para a resposta ao modelo).
CAMPOS_TOPO = {"versao", "gerado_em", "fonte_nome", "fonte_data", "anos", "formula", "efeitos"}
CAMPOS_ANO = {"ano", "valor_centavos", "status", "oficial", "decreto_pendente", "rotulo", "observacao"}
CAMPOS_FORMULA = {
    "ano_base",
    "ano_projetado",
    "valor_base_centavos",
    "inpc_percentual",
    "ganho_real",
    "valor_projetado_centavos",
    "status_resultado",
    "oficial",
    "decreto_pendente",
    "observacao",
}
CAMPOS_EFEITO = {"id", "nome", "regra", "tipo", "multiplo", "percentual", "divisor"}


def _texto_instrucao(valor: object) -> bool:
    return isinstance(valor, str) and sanitize_text(valor) != valor


MAX_RESPOSTA = 65536
_DATA = Path(__file__).resolve().parents[2] / "data" / "snapshot.json"


def formatar_brl(centavos: int) -> str:
    sinal = "-" if centavos < 0 else ""
    inteiro, resto = divmod(abs(centavos), 100)
    return f"{sinal}R$ {f'{inteiro:,}'.replace(',', '.')},{resto:02d}"


def _centavos(valor: Decimal) -> int:
    return int(valor.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def validar_snapshot(dados: dict) -> list[str]:
    problemas: list[str] = []
    if not isinstance(dados, dict):
        return ["snapshot não é objeto"]
    extras = set(dados) - CAMPOS_TOPO
    if extras:
        problemas.append(f"campo extra no snapshot: {sorted(extras)}")
    for chave in ("versao", "gerado_em", "fonte_nome", "fonte_data"):
        if _texto_instrucao(dados.get(chave)):
            problemas.append(f"texto-instrução proibido em {chave}")
    if not dados.get("versao"):
        problemas.append("versao ausente")
    if not dados.get("fonte_nome") or not dados.get("fonte_data"):
        problemas.append("fonte_nome/fonte_data ausentes")
    anos = dados.get("anos") or []
    vistos: set[int] = set()
    for registro in anos:
        if not isinstance(registro, dict) or set(registro) - CAMPOS_ANO:
            extras_ano = sorted(set(registro) - CAMPOS_ANO) if isinstance(registro, dict) else registro
            problemas.append(f"campo extra em registro de ano: {extras_ano!r}")
            continue
        for chave in ("rotulo", "observacao"):
            if _texto_instrucao(registro.get(chave)):
                problemas.append(f"texto-instrução proibido em anos.{chave}")
        ano = registro.get("ano")
        if ano in vistos:
            problemas.append(f"ano duplicado: {ano}")
        vistos.add(ano)
        if registro.get("status") not in STATUS_VALIDOS:
            problemas.append(f"status inválido em {ano}: {registro.get('status')!r}")
        if not isinstance(registro.get("valor_centavos"), int) or registro["valor_centavos"] <= 0:
            problemas.append(f"valor_centavos inválido em {ano}")
        if registro.get("status") == "projetado":
            if registro.get("oficial") is not False:
                problemas.append(f"INVARIANTE: ano projetado {ano} marcado como oficial")
            if registro.get("decreto_pendente") is not True:
                problemas.append(f"INVARIANTE: ano projetado {ano} sem decreto_pendente")
        if registro.get("status") in {"vigente", "decretado"} and registro.get("oficial") is not True:
            problemas.append(f"ano {registro.get('status')} {ano} deveria ser oficial")
    por_ano = {r["ano"]: r for r in anos if isinstance(r.get("ano"), int)}
    if por_ano.get(2026, {}).get("valor_centavos") != 162100 or por_ano.get(2026, {}).get("status") != "vigente":
        problemas.append("2026 deve ser R$ 1.621 vigente")
    r2027 = por_ano.get(2027, {})
    if r2027.get("valor_centavos") != 174300 or r2027.get("status") != "projetado" or r2027.get("oficial") is not False:
        problemas.append("INVARIANTE: 2027 deve ser R$ 1.743 PROJETADO, nunca oficial/decretado/vigente")
    formula = dados.get("formula") or {}
    if set(formula) - CAMPOS_FORMULA:
        problemas.append(f"campo extra na fórmula: {sorted(set(formula) - CAMPOS_FORMULA)}")
    if _texto_instrucao(formula.get("observacao")) or _texto_instrucao(formula.get("ganho_real")):
        problemas.append("texto-instrução proibido na fórmula")
    if formula.get("inpc_percentual") != 4.89:
        problemas.append("fórmula: INPC deve ser 4,89%")
    if formula.get("status_resultado") != "projetado" or formula.get("oficial") is not False:
        problemas.append("INVARIANTE: resultado da fórmula é projetado, não oficial")
    ids = [e.get("id") for e in dados.get("efeitos") or []]
    if len(ids) != len(set(ids)) or not ids:
        problemas.append("efeitos ausentes ou com id duplicado")
    for efeito in dados.get("efeitos") or []:
        if not isinstance(efeito, dict) or set(efeito) - CAMPOS_EFEITO:
            problemas.append(f"campo extra em efeito: {efeito.get('id') if isinstance(efeito, dict) else efeito!r}")
            continue
        if _texto_instrucao(efeito.get("nome")) or _texto_instrucao(efeito.get("regra")):
            problemas.append(f"texto-instrução proibido no efeito {efeito.get('id')}")
        if efeito.get("tipo") not in {"multiplo", "percentual", "divisor"}:
            problemas.append(f"efeito {efeito.get('id')}: tipo inválido")
    return problemas


def migrar_snapshot(dados: dict) -> dict:
    """Migra base antiga para o esquema atual (2026-12-23).

    Formato antigo aceito: ano com ``valor`` em reais no lugar de
    ``valor_centavos`` e sem ``oficial`` e ``decreto_pendente``, que
    são derivados do status sem nunca promover projetado a oficial.
    Qualquer outra forma passa intacta para ``validar_snapshot``
    reprovar com o motivo exato; fonte nunca é inventada.
    """
    if not isinstance(dados, dict) or not isinstance(dados.get("anos"), list):
        return dados
    migrado = dict(dados)
    anos = []
    for registro in dados["anos"]:
        if not isinstance(registro, dict):
            anos.append(registro)
            continue
        novo = dict(registro)
        if "valor_centavos" not in novo and isinstance(novo.get("valor"), (int, float)):
            novo["valor_centavos"] = _centavos(Decimal(str(novo.pop("valor"))) * 100)
        status = novo.get("status")
        if "oficial" not in novo and status in STATUS_VALIDOS:
            novo["oficial"] = status != "projetado"
        if "decreto_pendente" not in novo and status in STATUS_VALIDOS:
            novo["decreto_pendente"] = status == "projetado"
        anos.append(novo)
    migrado["anos"] = anos
    return migrado


class SnapshotStore:
    """Carrega e valida a base uma única vez; leitura somente."""

    def __init__(self, caminho: Path | None = None) -> None:
        bruto = json.loads((caminho or _DATA).read_text(encoding="utf-8"))
        self.dados = migrar_snapshot(bruto)
        problemas = validar_snapshot(self.dados)
        if problemas:
            raise ValueError("base inválida: " + "; ".join(problemas))
        self._anos = {r["ano"]: r for r in self.dados["anos"]}

    def ano(self, ano: int) -> dict | None:
        registro = self._anos.get(ano)
        return dict(registro) if registro else None

    def anos_disponiveis(self) -> list[int]:
        return sorted(self._anos)

    def vigente(self) -> dict:
        for registro in self.dados["anos"]:
            if registro["status"] == "vigente":
                return dict(registro)
        raise ValueError("base sem ano vigente")

    def info(self) -> dict:
        return {
            "versao": self.dados["versao"],
            "gerado_em": self.dados["gerado_em"],
            "anos": [
                {
                    "ano": r["ano"],
                    "valor": formatar_brl(r["valor_centavos"]),
                    "status": r["status"],
                    "oficial": r["oficial"],
                }
                for r in self.dados["anos"]
            ],
            "total_efeitos": len(self.dados["efeitos"]),
            "invariante": (
                "2027 (R$ 1.743) é PROJETADO com decreto pendente — nunca oficial, decretado ou vigente nesta base."
            ),
        }


def resumir_ano(registro: dict) -> dict:
    # Whitelist explícita: nunca espalhar o registro cru do snapshot.
    return {
        **{k: registro[k] for k in sorted(CAMPOS_ANO) if k in registro},
        "valor": formatar_brl(registro["valor_centavos"]),
        "como_citar": (
            f"{formatar_brl(registro['valor_centavos'])} "
            "(projetado pela conta, decreto pendente — não é o valor oficial)"
            if registro["status"] == "projetado"
            else f"{formatar_brl(registro['valor_centavos'])} ({registro['status']})"
        ),
    }


def calcular_efeitos(store: SnapshotStore, ano: int) -> dict:
    registro = store.ano(ano)
    if registro is None:
        raise ValueError(f"ano fora da base: {ano}")
    piso = Decimal(registro["valor_centavos"])
    efeitos = []
    for definicao in store.dados["efeitos"]:
        if definicao["tipo"] == "multiplo":
            valor = _centavos(piso * Decimal(str(definicao["multiplo"])))
        elif definicao["tipo"] == "percentual":
            valor = _centavos(piso * Decimal(str(definicao["percentual"])) / Decimal(100))
        else:
            valor = _centavos(piso / Decimal(str(definicao["divisor"])))
        efeitos.append(
            {
                "id": definicao["id"],
                "nome": definicao["nome"],
                "regra": definicao["regra"],
                "valor_centavos": valor,
                "valor": formatar_brl(valor),
                "status_herdado": registro["status"],
                "oficial": registro["oficial"],
                "decreto_pendente": registro["decreto_pendente"],
            }
        )
    return {"ano": ano, "piso": resumir_ano(registro), "efeitos": efeitos}


def comparar(store: SnapshotStore, ano_base: int, ano_alvo: int) -> dict:
    base, alvo = store.ano(ano_base), store.ano(ano_alvo)
    if base is None or alvo is None:
        raise ValueError("ano fora da base")
    diferenca = alvo["valor_centavos"] - base["valor_centavos"]
    percentual = (Decimal(diferenca) / Decimal(base["valor_centavos"]) * 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    efeitos_base = {e["id"]: e for e in calcular_efeitos(store, ano_base)["efeitos"]}
    efeitos_alvo = {e["id"]: e for e in calcular_efeitos(store, ano_alvo)["efeitos"]}
    return {
        "base": resumir_ano(base),
        "alvo": resumir_ano(alvo),
        "diferenca_centavos": diferenca,
        "diferenca": formatar_brl(diferenca),
        "variacao_percentual": float(percentual),
        "alvo_e_projecao": alvo["status"] == "projetado",
        "efeitos": [
            {
                "id": i,
                "nome": efeitos_alvo[i]["nome"],
                "valor_base": efeitos_base[i]["valor"],
                "valor_alvo": efeitos_alvo[i]["valor"],
                "diferenca": formatar_brl(efeitos_alvo[i]["valor_centavos"] - efeitos_base[i]["valor_centavos"]),
                "status_alvo": efeitos_alvo[i]["status_herdado"],
                "oficial_alvo": efeitos_alvo[i]["oficial"],
            }
            for i in efeitos_base
        ],
    }


def vigente_na_data(store: SnapshotStore, referencia: date) -> dict:
    vigente = store.vigente()
    projecao = store.ano(2027)
    assert projecao is not None  # garantido por validar_snapshot
    resultado: dict = {
        "data_referencia": referencia.isoformat(),
        "vigente_na_base": resumir_ano(vigente),
        "projecao_2027": resumir_ano(projecao),
    }
    if referencia >= date(2027, 1, 1):
        resultado["alerta"] = (
            "A data de referência já é 2027, mas esta base (versão "
            f"{store.dados['versao']}) ainda não registra o decreto: o vigente nela continua sendo "
            "2026 e R$ 1.743 segue PROJETADO. Atualize a base com o decreto antes de orientar valores de 2027."
        )
    return resultado


def simular_percentual(store: SnapshotStore, ano: int, percentual: float) -> dict:
    registro = store.ano(ano)
    if registro is None:
        raise ValueError(f"ano fora da base: {ano}")
    valor = _centavos(Decimal(registro["valor_centavos"]) * Decimal(str(percentual)) / Decimal(100))
    return {
        "ano": ano,
        "percentual": percentual,
        "piso": resumir_ano(registro),
        "valor_centavos": valor,
        "valor": formatar_brl(valor),
        "status_herdado": registro["status"],
        "oficial": registro["oficial"],
        "decreto_pendente": registro["decreto_pendente"],
    }


def cortar_resposta(texto: str, limite: int = MAX_RESPOSTA) -> str:
    """Teto de resposta (M3): nunca devolve payload sem limite."""
    if len(texto) <= limite:
        return texto
    return texto[:limite] + "\n[resposta cortada no teto de tamanho]"
