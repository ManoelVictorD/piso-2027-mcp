# Política de Segurança — piso-2027-mcp

## Reportar vulnerabilidade

Use o **Private Vulnerability Reporting** deste repositório (aba Security → Report a vulnerability) ou escreva para victorduarterabelo@gmail.com. Não abra issue pública com detalhe explorável antes da correção. Resposta inicial em até 7 dias.

## Escopo e desenho

- Servidor MCP local (stdio; HTTP/SSE só em localhost), **sem rede, sem segredos, sem persistência e sem dado pessoal** — nenhuma tool aceita CPF, nome ou empresa (`extra="forbid"`).
- Validação de entrada por tool (M1), rate limit (M2), teto de resposta (M3) e saída marcada como dado/sanitizada contra prompt injection (M4).
- A invariante de domínio também é controle de segurança da informação: 2027 projetado nunca é servido como oficial; base adulterada para cravar a projeção é rejeitada na carga.
- Dependências pinadas e auditadas no CI (pip-audit, Trivy, Socket, Dependabot com cooldown); Actions fixadas por SHA com lockfile verificado.

## Versões suportadas

A versão mais recente da branch `main` e a base de dados mais recente (`data/snapshot.json`). Correção de segurança sai como nova versão, com a base revalidada.
