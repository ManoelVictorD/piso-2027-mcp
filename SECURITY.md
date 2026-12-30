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

## Análise de causa raiz de vulnerabilidade (A196, ESP-12)

Registro vivo no padrão SSDF RV.3 (NIST SP 800-218): vulnerabilidade
confirmada ganha causa registrada além do sintoma, causas são
relidas ao longo do tempo em busca de padrão, o restante do
software é revisado em busca de semelhante da mesma classe com
correção proativa e o processo muda quando a causa puder voltar.

Caso já confirmado neste repositório: corrida de sistema de arquivos no verificador adversarial, alerta CodeQL js/file-system-race (commit 20f87b1). Causa raiz registrada:
o verificador conferia o arquivo e depois abria pelo caminho, janela em que o alvo podia ser trocado entre a conferência e a leitura. Varredura de semelhantes feita a partir dele: scripts vizinhos que conferem e abrem arquivo foram relidos pelo mesmo padrão de conferência separada da abertura.
Mudança de processo para a causa não voltar: leitura de arquivo em ferramenta nasce pelo descritor aberto uma única vez, com teste de troca entre conferência e leitura; alerta novo registra classe e causa aqui. Toda
correção nova de vulnerabilidade entra neste registro no mesmo
commit da correção, com classe, causa, alcance da varredura e
teste de regressão nomeado; correção sem causa registrada não
fecha o caso.
