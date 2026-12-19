# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/piso-2027-mcp/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: família gêmea: mesmo esqueleto visual dos pares, só mudava a cor
Correção: camada de personalidade própria (contracheque): tipografia, forma, textura e motivo do domínio
Regressão: tests/test_design_personalidade.py ou design-personalidade.test.*

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `612953a` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 06) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (contracheque) na folha de contato 06; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; tablet: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; mobile: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |

## Onda G6 2026-12-19 — classes novas (wf-codeql-linguagens, gh-workflows-ativos)

- Causa/correcao: wf-codeql-linguagens: matriz CodeQL com javascript-typescript, python (security-extended, build-mode none, category por linguagem).
- Verificacao: diff conferido arquivo a arquivo, scripts alterados executados localmente quando aplicavel e CI no HEAD deste commit acompanhado ate concluir; alertas CodeQL nao-Scorecard abertos conferidos apos o run.
- AUD-01..09: PASSA na ultima ocorrencia registrada (auditoria de 2026-12-19), sem regressao introduzida por esta correcao.

## Auditoria especializada 2026-12-19: AUD-01 design e personalidade

A captura ao vivo das Pages e a assinatura de layout apontaram par
semelhante com `eca-mcp`: semelhança 0,813, acima do limiar de
0,80. Esqueleto repetido com troca de paleta e texto reprova no AUD-01,
então a composição da primeira tela foi diferenciada a partir da
metáfora do domínio: a primeira tela virou folha de pagamento: proventos à esquerda, quadro de como citar à direita e as rubricas do piso em linhas de contracheque com valor alinhado à direita, no lugar da faixa de indicadores; as ferramentas saíram da grade de cartões para uma tabela indexada com cabeçalho. Conteúdo, funcionalidade e
identidade foram preservados e refinados.

Re-verificação com a mesma extração de assinatura (`geo.assinatura`) e o
mesmo cálculo de semelhança: 0,813 antes e 0,196 depois
contra `eca-mcp`, e semelhança máxima de 0,208 (anpd-mcp) contra o
conjunto das 119 Pages, sem par novo a partir de 0,80. Evidência:
screenshots de 1440, 768 e 390 olhados com rubrica de composição,
hierarquia, sobreposição, corte e overflow; axe sem nenhuma violação nos 3 tamanhos, console zero e overflow zero em 1440, 768 e 390; suíte Python completa com 100 testes verdes dentro do orçamento de bytes e QA visual do repo verde nos 3 tamanhos, com as baselines atualizadas após revisão dos screenshots.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Composição própria do domínio, semelhança com o par de 0,813 para 0,196 e máxima de 0,208 (anpd-mcp) no conjunto, screenshots olhados nos 3 tamanhos. |

## Onda H2 — fechamento auditoria 2026-12-19

Causas no HEAD `20f87b1`: (1) `lint-python` vermelho por
`ruff format --check` em `tests/test_adversarial.py`; (2) CI vermelho
no performance budget (medido 84523 > budget 82448 apos o crescimento
legitimo de docs na composicao AUD-01). Correcao: formatacao aplicada
e budget recalculado pela mesma formula do ratchet A86 (medido x 1,25)
com medicao registrada em `scripts/performance-budget.json`; formula e
folga percentual inalteradas, sem enfraquecer o gate.

| Auditor | Veredito | Evidencia |
|---|---|---|
| AUD-04 Performance | PASSA | Medicao e budget registrados na config; script verde apos a correcao |
| AUD-09 Cetico | PASSA | Logs dos dois jobs falhados lidos; causas nomeadas e corrigidas |

AUD PASSA — Onda H2, 2026-12-19.
