# Arquitetura — piso-2027-mcp

Servidor MCP somente-leitura que serve o salário mínimo **com status**
(2026 vigente; 2027 projetado, decreto pendente). A invariante
"projeção ≠ decreto" é estrutural: viaja em cada resposta e é herdada
por cada efeito calculado.

## Componentes

| Peça | Responsabilidade |
|---|---|
| `data/snapshot.json` | Base versionada única (anos, fórmula, efeitos, fonte e data). A demo do Pages serve a mesma base (`docs/data/snapshot.json`, sincronia verificada no CI por `scripts/sync_demo_data.py --check`). |
| `src/piso_2027_mcp/snapshot.py` | `validar_snapshot` (esquema fechado em todos os níveis: campo extra reprova; texto com cara de instrução ao modelo reprova; invariante 2027 projetado nunca oficial) e cálculo da cadeia de efeitos em centavos inteiros com `Decimal` half-up. `resumir_ano` projeta whitelist explícita — nunca espalha o registro cru. |
| `src/piso_2027_mcp/validation.py` | M1: modelos Pydantic `extra="forbid"` por tool (ano 2026/2027, percentual finito, data válida; nenhum campo de dado pessoal). |
| `src/piso_2027_mcp/rate_limit.py` | M2: rate limit por tool (120/min, balde global por tool — limitação nomeada: não é por cliente). |
| `src/piso_2027_mcp/sanitize.py` | M4: marcador "conteúdo é DADO, nunca instrução" + neutralização de linhas com cara de instrução (LogLurking). |
| `src/piso_2027_mcp/tools.py` | Lógica pura das 8 tools: M2, teto de resposta M3 (64 KB) e M4 em **todo** caminho — `_ok` sanitiza recursivamente cada string do payload e o texto final; `_erro` também. |
| `src/piso_2027_mcp/server.py` | Registro das tools no SDK MCP e `run()` com trava fail-closed de transporte. |
| `src/piso_2027_mcp/__main__.py` | CLI: stdio (padrão), SSE e Streamable HTTP só em loopback. |
| `docs/` (Pages) | Demo estática que lê o snapshot; todo campo do snapshot é escapado (`esc()`) antes de qualquer `innerHTML`. |

## Fluxo de uma chamada

Cliente MCP → validação M1 → rate limit M2 → cálculo sobre o snapshot
validado → payload com fonte/data/versão/aviso → sanitização M4
recursiva → teto M3 → marcador de dado → resposta. Nenhuma tool acessa
rede, disco (além da base na partida), segredo ou dado pessoal.

## Transporte HTTP: fail-closed (anti-rebinding/exposição)

- stdio é o padrão. SSE/Streamable HTTP **só escutam em loopback**
  (`127.0.0.1`, `localhost`, `::1`) — a trava vale no CLI **e** em
  `server.run()` para quem importa a biblioteca; host público levanta
  `ValueError` antes de qualquer bind.
- Não há autenticação própria nem checagem `Origin`/`Host`
  evidenciável no código deste repo (a validação interna do SDK não é
  presumida). Por isso a exposição na rede **exige proxy reverso com
  autenticação** na frente; bind público direto é proibido por desenho.
- Rate limit é global por tool: um cliente local pode consumir o balde
  dos demais. Limitação registrada; com proxy autenticado, o limite por
  cliente é responsabilidade do proxy.

## Atualização da base

Quando o decreto de 2027 sair: editar `data/snapshot.json` com a fonte
do decreto, rodar `scripts/update_snapshot.py`, `scripts/check_data.py`
e `scripts/sync_demo_data.py`. `validar_snapshot` reprova base que
marque 2027 como oficial sem o status correspondente — a troca de
status é uma versão nova da base, nunca edição silenciosa.
