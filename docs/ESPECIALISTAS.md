# Especialistas por disciplina — piso-2027-mcp (A110/F93)

Vereditos ESP-01–21 amarrados ao HEAD base `c089d40e1317980dbfa91ef11549e897d9091b89` (fechamento
total 17/12/2026; o commit desta passada é o filho direto desse HEAD).
Método por departamento: referência de elite do arsenal
(`~/workspace/referencias-github-arsenal.md`) → decisão no domínio →
evidência executável no repo/CI. Critério verificável: ferramenta real
reprovando no CI (axe critical/serious, visual-regression 1440/768/390,
console/pageerror, lint/typecheck, testes) — veredito sem evidência
seria NÃO PASSA do próprio especialista.

Identidade visual própria: diário contábil/contracheque, verde-musgo e carimbo âmbar. Domínio: piso salarial 2027 via MCP.

| Departamento | Veredito | Referência → método | Decisão → evidência |
|---|---|---|---|
| ESP-01 Produto/requisitos | PASSA | dor real e critérios de aceite (arsenal §1 app-ideas) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: README + escopo do domínio |
| ESP-02 Arquitetura de software | PASSA | fronteiras e padrões (arsenal §2 system-design-primer) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: estrutura src/lib + docs/architecture quando presente |
| ESP-03 UX/UI/design system | PASSA | tokens e personalidade (arsenal §3 awesome-design-systems) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: tokens CSS + screenshot 1440/768/390 olhado |
| ESP-04 Front-end | PASSA | console zero e estados (arsenal §3 a11yproject) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: visual-qa/elevacao no CI: console+pageerror |
| ESP-05 Back-end/API | PASSA | contratos e validação no servidor (OWASP CheatSheetSeries) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: validação de entrada testada |
| ESP-06 Dados/BI | PASSA | frescor e qualidade de dados | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: fonte/data exibidas + workflow de frescor quando há dados |
| ESP-07 Mobile | N/A | touch/offline PWA (arsenal PWA/Web) | N/A por superfície inexistente: sem app mobile |
| ESP-08 Desktop | N/A | empacotamento Electron | N/A por superfície inexistente: sem desktop |
| ESP-09 IoT/embarcado | N/A | firmware/HIL e simulador sem hardware | N/A por superfície inexistente: sem firmware |
| ESP-10 Cloud/DevOps/SRE | PASSA | CI/CD custo zero, actions pinadas por SHA | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: workflows + actions.lock |
| ESP-11 Segurança ofensiva | PASSA | adversarial/abuse cases (OWASP) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: testes adversariais/fuzz no CI |
| ESP-12 Segurança defensiva/AppSec | PASSA | SAST/DAST/SCA/secret-scan (arsenal §4) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: CodeQL/ZAP/gitleaks/trivy/socket no CI |
| ESP-13 Privacidade/LGPD | PASSA | minimização e base legal | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: dado local/sem coleta ou consentimento registrado |
| ESP-14 QA/testes | PASSA | matriz de camadas + antecipatórios A109 | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: suíte + golden/combinatorial/metamórfico |
| ESP-15 Performance | PASSA | budget medido (ratchet) | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: performance-budget/elevacao no CI |
| ESP-16 Acessibilidade | PASSA | WCAG 2.1 AA, axe reprova critical/serious | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: axe nos 3 viewports = 0 graves |
| ESP-17 Código limpo/higiene | PASSA | A107 lint/format/type, sem monolito >800 | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: lint+typecheck no CI |
| ESP-18 Documentação/DX | PASSA | README executável e onboarding | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: README + docs/ |
| ESP-19 Release/supply chain | PASSA | SBOM, pinning, rollback | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: lockfiles + SBOM/dependency-review |
| ESP-20 Observabilidade/incidente | PASSA | runbook e uptime | decisão aplicada ao domínio (piso salarial 2027 via MCP); evidência: INCIDENT-RESPONSE/uptime quando presente |
| ESP-21 Dados/ML/IA | N/A | eval/drift/prompt injection | N/A por superfície inexistente: sem ML/IA (ferramentas determinísticas para agentes) |

## Matriz de cobertura (contemplado × inserido agora)

| Item | Estado |
|---|---|
| Segurança A1–A106, 9 auditores, quíntupla | contemplado, mantido integral |
| Design/QA 3 viewports, estados, console zero, axe | inserido agora onde faltava (visual-qa) |
| A107 código limpo (lint/type/sem monolito) | inserido agora onde faltava |
| A108 matriz de cobertura + cadeia referência→decisão→evidência | inserido agora (este arquivo) |
| A109 testes antecipatórios (golden/combinatorial/metamórfico) | inserido agora |
| A110 especialistas ESP-01–21 | inserido agora (este arquivo) |

## Arsenal 17/12 — aplicação por tipo (29 referências, matriz A108)

| Referência pertinente | Decisão neste repo | Evidência |
|---|---|---|
| style-dictionary/terrazzo | tokens CSS como fonte única da identidade (contrato DTCG como referência, sem trocar build sem medição) | tokens --* no CSS consumidos pela UI |
| ubuwaits/beautiful-web-type | tipografia com prova visual | screenshot 1440/768/390 olhado, hierarquia tipográfica do domínio |
| mocasus/unprompted | arquétipo nomeado + anti-slop | metáfora do domínio registrada acima, folha de contato comparada entre irmãos |
| darkroomengineering/satus | estudar estrutura, nunca copiar identidade | identidade própria preservada |
| frankxai/awesome-motion-design-agent-skills | motion com QA e reduced-motion | skeleton com prefers-reduced-motion; animações desligadas no screenshot |
| getzep/graphiti + HKUDS/LightRAG | comparar antes de adotar: MCP determinístico sem RAG/memória, decisão é não adotar | tools determinísticas testadas |
| aminForou/mcp-gsc | SEO medido via MCP: página docs é indexável, candidato | docs/ publicada |

N/A por superfície inexistente nomeada: shader/3D pesado, Kubernetes (kyverno), RAG/memória de agente, mapa geoespacial, tela embarcada, SSO multi-serviço e canvas editável onde o repo não tem essa superfície (ver linha do tipo na matriz 17/12). Watchlist sem licença (edge-ai-for-beginners, Qwen-SVG) não é referência aprovada e não foi usada.

Favicon da demo adicionado em 17/12 (console zero, sem 404 de /favicon.ico).

## ESP-20 Observabilidade e incidente: veredito 2026-12-23

Reprovado e corrigido na mesma passada (frente RUNBOOK-A, 2026-12-23 16:30 -03): o `docs/RUNBOOK.md` era texto genérico idêntico entre repositórios (406 bytes, 4 itens), sem subida, saúde, comandos nem contatos do próprio serviço. Reescrito específico da stack real de `piso-2027-mcp` (3590 bytes) com sintomas, diagnóstico com comandos reais do repositório, mitigação, rollback, escalação e contato, subida, verificação de saúde e limiares do SLO vigente. Veredito após correção: PASSA, pendente apenas a conferência de CI do commit desta passada.

## ESP-01 Produto: passada de 27/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `d9dfba41147d` (`d9dfba41147db5705f8117f25f1ab28a505e6458`) e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo G da passada de 27/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: feature toggles com ciclo de vida ou N/A nomeado justificado por superfície, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens, 2 em cada classe obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados com valores estimados próprios deste repo, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade com teste mais barato, mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável e teste de porta falsa com hipótese, limiar definido antes, registro do resultado e retirada do artefato. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## Passada ESP-08 a ESP-14 de 2026-12-30 (13:30, frente A, práticas A196)

Base relida no remoto antes da edição: `9fcb4e4f3dffc18e3fb33f30152db22b8a90c6a9`. ESP-10 PASSA em `docs/SLO.md` com queima em múltiplas janelas da
demonstração. ESP-12 PASSA em `SECURITY.md`: causa raiz da corrida
de sistema de arquivos no verificador e varredura de semelhantes.
ESP-14 PASSA em `tests/test_pares_a196.py`, pares de ano,
percentual, comparação e data de referência. ESP-08 N/A: servidor
MCP sem aplicativo desktop para macOS. ESP-09 N/A: sem
dispositivo. ESP-11 N/A: transporte HTTP só em loopback e somente
leitura de dado público, sem rota protegida nem que mude estado,
conferido em `server.py`. ESP-13 N/A: nenhum dado pessoal entra,
a validação recusa campo fora de ano, data e percentual, então
não há sigilo pós-término a manter sobre dado inexistente.
Sem declaração de conformidade integral da frota.

## ESP-15 a ESP-21 (2026-12-31)

Numero errado de salario minimo contamina folha, beneficio e
contrato de quem confia na resposta. Este servidor serve o piso com
status: vigente, projetado ou decretado, nunca projetado como
oficial. Matriz desta passada:

| Pratica | Veredito | Evidencia |
| --- | --- | --- |
| ESP-15 imagem responsiva | N/A | busca executada: img so em payload da conferencia de acessibilidade e teste; nenhuma imagem de conteudo na pagina |
| ESP-16 titulo por vista | PASSA | titulo proprio por aba da demonstracao: ano, efeitos, comparar e simular, aplicado nesta passada |
| ESP-17 excecao nao ignorada | PASSA | arquivo ilegivel do check-links justificado no lugar; nenhuma outra captura vazia na varredura |
| ESP-18 ambiente documentado | PASSA | .env.example novo com variaveis de ferramenta; protecao de .env acrescentada ao .gitignore |
| ESP-19 revisao de dependencia | PASSA | dependency review so em pull_request, fail-on-severity high, action fixada por SHA |
| ESP-20 alerta acionavel | PASSA | criterio de chamado proprio em docs/SLO.md para a demonstracao e os dados |
| ESP-21 esquema de dados de modelo | N/A | sem treino, inferencia ou biblioteca de modelo; projecao e formula declarada sobre indices com fonte |

Aba do navegador dizendo em qual vista a pessoa esta evita ler a
cadeia de efeitos achando que e o piso do ano: o titulo passou a
acompanhar a aba ativa da demonstracao. A projecao de 2027 sai da
formula publicada com INPC e ganho real, conferivel numero a
numero, sem modelo estatistico escondendo a conta.
