# Matriz de testes — piso-2027-mcp (A65)

89 testes automatizados expandidos dos `parametrize` (tools 30 + validação 40 + adversário 11 + E2E MCP 2 + regressão da auditoria 6).

Regra: camada só é declarada com evidência localizável (arquivo de teste, job de CI ou leitura ao vivo); o resto é **GAP** nomeado ou **N/A** por superfície inexistente — nunca por improbabilidade, custo ou conveniência. Enumeração completa das 40 camadas da matriz vigente.

| Camada | Estado | Evidência / justificativa |
|---|---|---|
| Unidade | ✅ | 89 testes expandidos: tools 30, validação 40, adversário 11, E2E 2, regressão auditoria 6 |
| Componente | GAP nomeado | tools testadas via lógica pura; sem componente isolado da demo — dono: mantenedor |
| Integração | ✅ | handshake MCP real com cliente do SDK (`tests/test_e2e_mcp.py`) |
| Contrato/API | ✅ | schema Pydantic `extra=forbid` por tool + lista de tools no E2E |
| Sistema | ✅ | Streamable HTTP em localhost ponta a ponta no E2E |
| E2E/UI | ✅ | demo com console-check no CI (`scripts/check_console.py`) |
| Acessibilidade | GAP nomeado | HTML semântico/aria-live; sem auditoria automatizada (axe) — dono: mantenedor |
| Visual/regressão | GAP nomeado | sem screenshot diff automatizado — dono: mantenedor |
| Performance | GAP nomeado | rate limit 120/min testado; sem orçamento de latência medido |
| Carga | GAP nomeado | sem teste de carga dedicado (servidor local somente-leitura, sem SLO público) |
| Estresse | GAP nomeado | rajada coberta no adversário; sem estresse além do rate limit |
| Soak | GAP nomeado | sem soak de longa duração do servidor stdio/HTTP |
| Spike | GAP nomeado | sem teste de pico súbito além da rajada do rate limit |
| Segurança SAST | ✅ | Ruff, Bandit, CodeQL security-extended, Semgrep no CI |
| Segurança DAST | ✅ | ZAP baseline na demo publicada (`zap.yml`) |
| Segurança IAST | N/A | sem aplicação web servida com login; MCP local + demo estática |
| SCA | ✅ | pip-audit, Trivy, Socket, SBOM, Dependabot com cooldown, Actions por SHA + `actions.lock` |
| Secret scan | ✅ | Gitleaks histórico + TruffleHog + pre-commit |
| Fuzz | ✅ | `fuzz/fuzz_validate.py` + workflow `fuzz.yml` (validação/sanitização/invariante) |
| Pentest | GAP nomeado | sem pentest dedicado; adversário M4/LogLurking testado — dono: mantenedor |
| Mutação | GAP nomeado | sem mutation testing — dono: mantenedor |
| Property-based | ✅ | Hypothesis na validação/sanitização (dev pinado) |
| Snapshot | ✅ | snapshot versionado validado + sincronia demo (`scripts/check_data.py`, `sync_demo_data.py --check`) |
| Compatibilidade | GAP nomeado | Python 3.12.16 pinado; sem matriz de clientes MCP/navegadores |
| Dispositivo | GAP nomeado | demo sem teste em dispositivo real |
| Responsivo | GAP nomeado | sem teste de breakpoint automatizado |
| Offline/PWA | N/A | sem PWA; servidor local já opera offline |
| Migração/dados | GAP nomeado | troca de versão da base sem teste de migração automatizado |
| Backup/restore | N/A | sem persistência própria; base é arquivo versionado no repo |
| Caos/resiliência | GAP nomeado | sem injeção de falha (snapshot ausente/corrompido reprova na partida — validado) |
| Observabilidade | ✅ | uptime da demo + Scorecard; respostas com fonte/data/versão |
| Aceitação/UAT | GAP nomeado | sem UAT formal; invariante projeção≠decreto testada |
| Regressão | ✅ | suíte completa no CI + `tests/test_regressao_auditoria.py` |
| Smoke/sanidade | ✅ | uptime da demo + E2E MCP no CI |
| Exploratório | GAP nomeado | sem sessão charter registrada |
| i18n | N/A | produto pt-BR por desenho (salário mínimo brasileiro) |
| Usabilidade | GAP nomeado | sem teste com usuário/modelo real além do E2E |
| Conformidade LGPD | ✅ | nenhuma tool coleta dado pessoal; campo pessoal rejeitado (M1) |
| Firmware/HIL | N/A | nenhuma superfície de hardware/firmware |
| Console silencioso (A39) | ✅ | `scripts/check_console.py` no CI |


## Elevação onda 1 — 16/12/2026

- Coverage: coverage.py 7.18.0 no CI (`python -m coverage run -m pytest -q && python -m coverage report`),
  medido 80% em src/piso_2027_mcp, threshold ratchet 77% em
  pyproject `[tool.coverage.report] fail_under` (margem de ambiente; meta ≥90 em subida).
- Frescor: `gerado_em` em data/snapshot.json com validade de 60 dias
  conferida em tests/test_elevacao.py — CI falha quando vence.
- innerHTML: ocorrências confirmadas com `esc()` em todo dado interpolado;
  prova executável de payload no job axe; guarda estática na suíte.
- Restante honesto: screenshot visual de navegador, pentest, dispositivo,
  responsivo, i18n e demais GAPs da tabela seguem abertos com dono/prazo.
