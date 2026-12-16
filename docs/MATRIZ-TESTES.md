# Matriz de testes por camada — piso-2027-mcp (A65)

Regra: camada só é declarada com evidência localizável (arquivo de teste, job de CI ou leitura ao vivo); o resto é GAP nomeado ou N/A por superfície inexistente — nunca por improbabilidade.

| Camada | Cobertura | Evidência |
|---|---|---|
| Unidade (domínio) | Efeitos exatos 2026/2027, comparação, simulação, formatação BRL, vigente na data | `tests/test_tools.py` |
| Invariante de domínio | 2027 projetado nunca oficial; base adulterada rejeitada; fórmula projetada | `tests/test_tools.py`, `tests/test_adversarial.py` |
| Validação de entrada (M1) | Ano/tipo/campo extra/dado pessoal, percentual (NaN/inf/casas), data, anos iguais | `tests/test_validation.py` |
| Adversário (A21/M4) | Prompt injection neutralizada, marcador de dado, rajada/rate limit, teto de resposta | `tests/test_adversarial.py` |
| Integração MCP | Handshake real com cliente oficial do SDK, lista de tools, chamadas e erro de validação | `tests/test_e2e_mcp.py` (stdio) |
| E2E transporte HTTP | Streamable HTTP em localhost, comparação ponta a ponta | `tests/test_e2e_mcp.py` |
| Propriedade/fuzz | Validação e sanitização sob entrada aleatória; invariante sob fuzz | `fuzz/fuzz_validate.py` + workflow `fuzz.yml` |
| Dados | Esquema, fonte, invariante, meta coerente, demo sincronizada | `scripts/check_data.py`, `scripts/sync_demo_data.py --check` no CI |
| Interface/demo | Console do navegador totalmente silencioso (A39), interação nas abas | `scripts/check_console.py` no CI |
| Segurança estática | Ruff, Bandit, CodeQL security-extended, Semgrep | workflow `ci.yml` |
| Segredos | Gitleaks histórico completo + TruffleHog com verificação, pre-commit | `ci.yml`, `secret-scan.yml`, `.pre-commit-config.yaml` |
| Dependências/supply chain | pip-audit, Trivy, Socket, SBOM, Dependabot com cooldown, Actions por SHA + lock | `ci.yml`, `socket.yml`, `actions.lock` |
| DAST | ZAP baseline na demo publicada | `zap.yml` |
| Postura do repo | Scorecard, canary-trava A49, uptime da demo | `scorecard.yml`, `canary-trava.yml`, `uptime.yml` |
| Acessibilidade | HTML semântico, `aria-live` no resultado, contraste da identidade | inspeção da demo; GAP nomeado: sem auditoria automatizada de acessibilidade nesta versão |
| Performance/carga | Rate limit testado; servidor local somente-leitura | GAP nomeado: sem teste de carga dedicado (superfície local, sem SLO público) |
| Mobile/desktop/IoT/firmware/HIL | — | N/A: superfícies inexistentes neste projeto |
| Banco/auth/pagamento | — | N/A: sem persistência, sem autenticação, sem pagamento por desenho |
