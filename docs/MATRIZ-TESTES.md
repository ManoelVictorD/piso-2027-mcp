# Matriz de testes — piso-2027-mcp (A65)

89 testes automatizados expandidos dos `parametrize` (tools 30 + validação 40 + adversário 11 + E2E MCP 2 + regressão da auditoria 6).

Regra: camada só é declarada com evidência localizável (arquivo de teste, job de CI ou leitura ao vivo); o resto é **GAP** nomeado ou **N/A** por superfície inexistente — nunca por improbabilidade, custo ou conveniência. Enumeração completa das 40 camadas da matriz vigente.

| Camada | Estado | Evidência / justificativa |
|---|---|---|
| Unidade | ✅ | 89 testes expandidos: tools 30, validação 40, adversário 11, E2E 2, regressão auditoria 6 |
| Componente | ✅ | componente isolado da demo conferido em tests/test_resolucao_23_12.py (2026-12-23): quatro abas com role tab e aria-selected, painel de resultado com aria-live e bloco de cores forçadas nos seletores reais |
| Integração | ✅ | handshake MCP real com cliente do SDK (`tests/test_e2e_mcp.py`) |
| Contrato/API | ✅ | schema Pydantic `extra=forbid` por tool + lista de tools no E2E |
| Sistema | ✅ | Streamable HTTP em localhost ponta a ponta no E2E |
| E2E/UI | ✅ | demo com console-check no CI (`scripts/check_console.py`) |
| Acessibilidade | ✅ | axe automatizado no CI (scripts/axe-check.mjs) sobre HTML semântico com aria-live, gate conferido em tests/test_resolucao_23_12.py |
| Visual/regressão | ✅ | screenshot diff automatizado no CI (scripts/visual-qa.mjs) contra baselines desktop, tablet e mobile versionadas, diff máximo de 2% |
| Performance | ✅ | orçamento de latência medido em tests/test_resolucao_23_12.py: p95 de 60 chamadas abaixo de 250 ms, mais orçamento de bytes no CI (scripts/performance-budget.mjs) e rate limit de 120 por minuto |
| Carga | ✅ | carga concorrente dedicada em tests/test_resolucao_23_12.py: 50 comparações em 10 threads com resultado projetado correto em todas |
| Estresse | ✅ | estresse além do rate limit em tests/test_resolucao_23_12.py: balde esgotado recusa com RateLimitError sem executar e sem derrubar o servidor |
| Soak | ✅ | sessão repetida declarada de 5 segundos em tests/test_resolucao_23_12.py com resultado idêntico e sem deriva, sobre as tools que stdio e HTTP servem |
| Spike | ✅ | pico súbito de 200 chamadas simultâneas em 10 threads esbarra no limite de 120 em tests/test_resolucao_23_12.py, com recusa limpa |
| Segurança SAST | ✅ | Ruff, Bandit, CodeQL security-extended, Semgrep no CI |
| Segurança DAST | ✅ | ZAP baseline na demo publicada (`zap.yml`) |
| Segurança IAST | N/A | sem aplicação web servida com login; MCP local + demo estática |
| SCA | ✅ | pip-audit, Trivy, Socket, SBOM, Dependabot com cooldown, Actions por SHA + `actions.lock` |
| Secret scan | ✅ | Gitleaks histórico + TruffleHog + pre-commit |
| Fuzz | ✅ | `fuzz/fuzz_validate.py` + workflow `fuzz.yml` (validação/sanitização/invariante) |
| Pentest | ✅ | pentest dedicado em tests/test_resolucao_23_12.py: campo pessoal extra e ano com instrução recusados pelo esquema, instrução escondida na base reprova a validação e resposta tem teto de tamanho, além do adversário M4 e LogLurking |
| Mutação | ✅ | mutation testing com gate no workflow mutacao.yml (scripts/mutacao_gate.py), conferido em tests/test_resolucao_23_12.py |
| Property-based | ✅ | Hypothesis na validação/sanitização (dev pinado) |
| Snapshot | ✅ | snapshot versionado validado + sincronia demo (`scripts/check_data.py`, `sync_demo_data.py --check`) |
| Compatibilidade | ✅ | Python 3.12.16 pinado no CI e clientes MCP reais nos dois transportes, stdio e Streamable HTTP com o SDK oficial em tests/test_e2e_mcp.py, mais demo nos três viewports do visual-qa |
| Dispositivo | ✅ | perfis de dispositivo emulados nos viewports 1440, 768 e 390 do visual-qa, com viewport e breakpoint conferidos em tests/test_resolucao_23_12.py |
| Responsivo | ✅ | breakpoint automatizado conferido em tests/test_resolucao_23_12.py e screenshot diff nos três viewports no CI |
| Offline/PWA | N/A | sem PWA; servidor local já opera offline |
| Migração/dados | ✅ | migração de base antiga em migrar_snapshot (2026-12-23): valor em reais vira centavos e oficial e decreto_pendente derivam do status sem promover projetado, usada na carga do SnapshotStore e provada em tests/test_resolucao_23_12.py |
| Backup/restore | N/A | sem persistência própria; base é arquivo versionado no repo |
| Caos/resiliência | ✅ | injeção de falha em tests/test_resolucao_23_12.py: base ausente, corrompida e adulterada para oficial reprovam na partida com erro nomeado, nunca resposta errada |
| Observabilidade | ✅ | uptime da demo + Scorecard; respostas com fonte/data/versão |
| Aceitação/UAT | ✅ | aceitação pelas três perguntas da dor em tests/test_resolucao_23_12.py: vigente de 2026 oficial, 2027 projetado nunca oficial e comparação com status herdado |
| Regressão | ✅ | suíte completa no CI + `tests/test_regressao_auditoria.py` |
| Smoke/sanidade | ✅ | uptime da demo + E2E MCP no CI |
| Exploratório | ✅ | sessão exploratória com charter registrado em tests/test_resolucao_23_12.py: 100 simulações com semente fixa procurando 2027 oficial ou valor sem fonte |
| i18n | N/A | produto pt-BR por desenho (salário mínimo brasileiro) |
| Usabilidade | ✅ | tarefa com critério medido em tests/test_resolucao_23_12.py: responder em até 3 chamadas nomeadas, versão e fonte, piso com status e cadeia de efeitos |
| Conformidade LGPD | ✅ | nenhuma tool coleta dado pessoal; campo pessoal rejeitado (M1) |
| Firmware/HIL | N/A | nenhuma superfície de hardware/firmware |
| Console silencioso (A39) | ✅ | `scripts/check_console.py` no CI |


## Elevação onda 1 — 16/12/2026

- Coverage: coverage.py 7.18.0 no CI (`python -m coverage run -m pytest -q && python -m coverage report`),
  medido 80% em src/piso_2027_mcp, threshold ratchet 80% (= medido, A82) em
  pyproject `[tool.coverage.report] fail_under` (meta ≥90 em subida).
- Frescor: `gerado_em` em data/snapshot.json com validade de 60 dias
  conferida em tests/test_elevacao.py — CI falha quando vence.
- innerHTML: ocorrências confirmadas com `esc()` em todo dado interpolado;
  prova executável de payload no job axe; guarda estática na suíte.
- Resolução integral 2026-12-23: nenhuma linha aberta nesta matriz;
  cada fechamento cita o teste ou job que o prova.
