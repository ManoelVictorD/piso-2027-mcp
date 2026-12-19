# Design — piso-2027-mcp

Personalidade registrada no fechamento das ondas de design (16/12/2026),
auditoria AUD-01/03/08 item a item sobre a folha de contato comparativa
nova das 86 interfaces (folha 06, desktop+mobile lado a lado,
arquivada no workspace do programa em
`hidden_files/design-2026-12-16/fechamento/folha-contato/`).

## Direção de arte

Motivo do domínio: **contracheque**. A identidade nasce do propósito do produto:
tipografia, textura, forma e cor próprias aplicadas sobre a estrutura da
tarefa — não é troca de cor/logo sobre molde genérico, não usa hero
centralizado com gradiente roxo/azul genérico como estrutura, nem emoji
como iconografia.

## Semelhança (AUD-01)

Vizinhos mais parecidos na folha de contato (distância de cor medida nos
screenshots desktop pós-correção): simples-mcp (distância de cor 0.044), processo-sem-pix (distância de cor 0.052), jornada-mcp (distância de cor 0.054). Diferenciação provada na
folha: motivo (contracheque), composição da primeira tela, cabeçalho e hierarquia
distintos dos vizinhos nomeados; o parentesco residual é o fundo claro de
leitura longa comum a ferramentas de documento, não o arquétipo.

## UX (AUD-03)

Roteiro executado nos 3 viewports (desktop 1440, tablet 768, mobile 390):
carga da tarefa principal, foco por teclado, rolagem até o fim e retorno ao
topo. Resultado: desktop: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; tablet: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; mobile: HTTP 200, 13 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0.

## Arsenal aplicado (AUD-08) — referência → decisão → evidência

| Referência | Decisão | Evidência |
|---|---|---|
| Baseline A92–A106 / regra 52 (design, QA visual, auditores especializados) | Personalidade do domínio (contracheque) registrada aqui e travada por regressão de design no repo | Folha de contato 06 olhada; screenshot antes/depois nos 3 viewports arquivado |
| WCAG 2.2 AA (contraste, foco visível, alvo de toque) | Foco de teclado e responsivo de uso verificados no roteiro AUD-03 | Roteiro acima: foco alcançável, overflow zero nos 3 viewports |
| Material do domínio do produto (documento/objeto real que o usuário reconhece) | Metáfora visual tirada desse material, não de template de dashboard | Motivo visível na primeira tela da folha de contato |
| Referência genérica de dashboard SaaS (sidebar + KPI cards copiados) | Rejeitada como arquétipo | Composição própria registrada acima; vizinhos nomeados sem cópia de molde |

## Diferenciação AUD-01 em 2026-12-19

Vizinho do par semelhante: `eca-mcp` (semelhança de assinatura de
layout 0,813 antes e 0,196 depois, limiar 0,80). A
diferenciação é de composição, não de paleta: a primeira tela virou folha de pagamento: proventos à esquerda, quadro de como citar à direita e as rubricas do piso em linhas de contracheque com valor alinhado à direita, no lugar da faixa de indicadores; as ferramentas saíram da grade de cartões para uma tabela indexada com cabeçalho.
Semelhança máxima contra o conjunto das 119 Pages depois da mudança:
0,208 (anpd-mcp).
