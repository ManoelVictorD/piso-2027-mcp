# piso-2027-mcp — Salário mínimo versionado: vigente × projetado × decretado

Servidor [MCP](https://modelcontextprotocol.io) que serve o salário mínimo brasileiro **com status**: 2026 **R$ 1.621 vigente**; 2027 **R$ 1.743 projetado pela conta** (INPC de 4,89% + ganho real), com **decreto pendente** — nunca cravado como oficial. Junto vêm a fórmula, os índices e a **cadeia de efeitos** calculada (piso do INSS/BPC, parcela mínima do seguro-desemprego, abono, DAS-MEI de 5%, carnê de 11%/20%, valor-hora com divisor 210). Cada resposta carrega **fonte, data e versão dos dados**.

**Demo:** https://manoelvictord.github.io/piso-2027-mcp/

## Captura de tela

![Captura de tela da interface do projeto](tests/visual-regression/baseline-desktop.png)

## Como usar

1. Veja a demonstração em https://manoelvictord.github.io/piso-2027-mcp/ para consultar o piso vigente, a projeção de 2027 e a cadeia de efeitos.
2. Para usar no seu cliente MCP, instale com `pip install -e .` e rode `piso-2027-mcp` (transporte stdio, o padrão).
3. A configuração típica de cliente MCP e a opção HTTP em localhost estão na seção Uso, mais abaixo.

## A dor

O piso de 2027 fecha em R$ 1.743 pela conta, mas o valor oficial só existe por decreto no fim de dezembro. Agente de IA que crava R$ 1.743 como oficial — ou responde R$ 1.621 — erra INSS, BPC, seguro-desemprego, abono e DAS do MEI de uma vez: contribuição abaixo do mínimo é mês que não conta, e benefício orientado pelo piso errado é expectativa errada de renda. Este servidor separa **projeção** de **valor decretado** por desenho: o status viaja em cada resposta e é herdado por cada efeito calculado.

## A invariante

> **2027 (R$ 1.743) é PROJETADO, com decreto pendente — nunca oficial, decretado ou vigente nesta base.**

Não é só texto: `validar_snapshot` **rejeita a base** se 2027 aparecer como vigente/decretado/oficial, e os testes cobrem a invariante (inclusive base adulterada). Quando o decreto sair, a base é versionada com a fonte do decreto — até lá, nenhum caminho do código apresenta a projeção como fato oficial.

## Ferramentas (8)

| Tool | O que responde |
|---|---|
| `piso_por_ano(ano)` | Piso do ano com status (2026 vigente · 2027 projetado) |
| `piso_vigente(data_referencia?)` | Vigente na base para a data; alerta se a data já é 2027 e a base ainda não tem o decreto |
| `piso_projecao_2027()` | Projeção de 2027, fórmula e efeitos projetados |
| `piso_formula()` | Fórmula e índices: INPC de 4,89% + ganho real sobre R$ 1.621 |
| `piso_efeitos(ano)` | Cadeia completa: INSS/BPC, seguro, abono, DAS-MEI 5%, carnê 11%/20%, hora/210 |
| `piso_comparar(ano_base, ano_alvo)` | Diferença piso a piso e efeito a efeito (+R$ 122,00 · +7,53%) |
| `piso_simular_percentual(ano, percentual)` | Percentual qualquer sobre o piso, herdando o status |
| `piso_base_info()` | Versão, anos, status e a invariante da base |

Valores de referência: DAS-MEI (5%) **R$ 81,05 → R$ 87,15** projetados; carnê 11% R$ 178,31 → R$ 191,73; carnê 20% R$ 324,20 → R$ 348,60; hora (divisor 210) R$ 7,72 → R$ 8,30. Dinheiro em centavos inteiros, `Decimal` com arredondamento half-up.

## Uso

```bash
pip install -e .
piso-2027-mcp                    # stdio (padrão)
python -m piso_2027_mcp --transport streamable-http --port 8000   # só localhost
```

Configuração típica de cliente MCP:

```json
{
  "mcpServers": {
    "piso-2027-mcp": { "command": "python", "args": ["-m", "piso_2027_mcp"] }
  }
}
```

## Base versionada

`data/snapshot.json` (versão `2026.12.16`) é a única fonte; a demo do Pages serve a mesma base (`docs/data/snapshot.json`, sincronia verificada no CI). Fonte registrada: pauta aprovada do lote GitHub 16/12/2026 (análise de mercado de 14/12/2026, aprovada em 14/12/2026 às 18:00). Nenhum decreto, artigo ou fonte oficial foi inventado. Para atualizar quando o decreto sair: edite a base com a fonte do decreto, rode `scripts/update_snapshot.py`, `scripts/check_data.py` e `scripts/sync_demo_data.py`.

## Segurança (baseline)

- **M1** validação Pydantic em cada tool, `extra="forbid"` — campo desconhecido ou dado pessoal (CPF/nome/empresa) é rejeitado; ano só 2026/2027, percentual finito até 100 com 2 casas.
- **M2** rate limit por tool (120/min). **M3** teto de resposta. **M4** saída marcada como dado e sanitizada contra prompt injection.
- Sem rede, sem segredos, sem persistência, sem dado de usuário. HTTP/SSE só em loopback, com trava fail-closed também em `server.run()` (exposição exige proxy autenticado — ver arquitetura).
- CI bloqueante: testes (inclui E2E MCP real stdio + Streamable HTTP), ruff, Bandit, Gitleaks, TruffleHog, pip-audit, CodeQL, Semgrep, Trivy, SBOM, Zizmor, console silencioso da demo, ZAP, Scorecard, Socket, fuzz agendado e trava do canário A49.
- Matriz de testes por camada: [docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md). Arquitetura: [docs/architecture.md](docs/architecture.md). Modelo de ameaças: [THREAT-MODEL.md](THREAT-MODEL.md). Resposta a incidente: [INCIDENT-RESPONSE.md](INCIDENT-RESPONSE.md).

- **Canary token (A49) plantado em 16/12/2026:** https://wu00weu2uxbjbz2wsmq6hqb1e.canarytokens.com/ — tripwire de detecção (web bug, memo conforme o repositório); se alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca acessada por nós; a trava `canary-trava` confere a presença aqui e no THREAT-MODEL sem acessar a URL.

## Limites honestos

- A base cobre 2026 (vigente) e 2027 (projetado). Não é consultoria previdenciária, trabalhista ou fiscal: confirme o decreto no Diário Oficial antes de orientar carnê, DAS ou benefício.
- O percentual do ganho real não é cravado nesta base (a pauta registra a conta fechando em R$ 1.743 com INPC de 4,89% + ganho real); o DAS-MEI aqui é só a parcela de INSS de 5%, sem os impostos fixos; o abono é a referência de até 1 piso (valor individual é proporcional aos meses trabalhados).

MIT © Manoel Victor Duarte
