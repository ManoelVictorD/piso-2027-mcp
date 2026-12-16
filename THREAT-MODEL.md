# THREAT-MODEL.md — piso-2027-mcp

Servidor MCP local, somente leitura, sem rede, sem segredos, sem persistência e sem dado pessoal. A superfície é: argumentos das 8 tools, a base versionada (`data/snapshot.json`), a demo estática do Pages e a cadeia de CI/CD. O ativo crítico não é confidencialidade — é **integridade do status**: projeção servida como decreto causa dano financeiro real (carnê/DAS/benefício pelo piso errado).

## Ameaças e controles

| Ameaça | Controle | Evidência |
|---|---|---|
| Agente crava R$ 1.743 como oficial | Status `projetado` + `oficial:false` + `decreto_pendente:true` em toda resposta; `como_citar` pronto; invariante validada na carga da base | `snapshot.py:validar_snapshot`; testes de invariante |
| Base adulterada (projeção virando decretado sem decreto) | Carga rejeita base que quebre a invariante; CODEOWNERS em `data/` e workflows | teste de base adulterada |
| Prompt injection via saída da tool (LogLurking) | Marcador de dado em toda resposta + neutralização de linhas-instrução (M4) | `sanitize.py`; testes adversários |
| Entrada hostil (ano/percentual/data, campo extra, dado pessoal) | Pydantic `extra="forbid"`, faixas fechadas, percentual finito (M1) | `validation.py`; testes de validação + fuzz |
| Rajada de chamadas / amplificação | Rate limit por tool 120/min (M2); teto de resposta (M3) | `rate_limit.py`; teste de rajada |
| Exposição na rede sem autenticação | HTTP/SSE só localhost; host externo recusado na CLI | `__main__.py` |
| Segredo vazado no repo/histórico | Gitleaks (histórico completo) + TruffleHog com verificação; pre-commit; push protection | workflows `ci.yml`/`secret-scan.yml` |
| Dependência comprometida / pacote malicioso | Pins exatos, pip-audit, Trivy, Socket, Dependabot com cooldown de 7 dias, SBOM | CI bloqueante |
| Workflow comprometido (injeção, pin trocado) | Actions por SHA + `actions.lock` (workflows + dependencies), Zizmor, permissões mínimas, `timeout-minutes` em todo job, sem `pull_request_target` | `.github/workflows/` |
| Demo Pages com XSS/clickjacking | CSP restritiva, frame-buster, sem entrada refletida sem escape, ZAP baseline, console silencioso (A39) | `docs/`; workflows `zap.yml` |
| Sondagem silenciosa do repo | Canary token A49 (abaixo) | trava `canary-trava.yml` |

- **Canary token (A49) plantado em 16/12/2026:** https://wu00weu2uxbjbz2wsmq6hqb1e.canarytokens.com/ — tripwire de detecção (web bug, memo conforme o repositório); se alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca acessada por nós; a trava `canary-trava` confere a presença aqui e no README sem acessar a URL.

## A57–A64 — cobertura por catálogo (baseline v2.24)

- **A57 catálogo de ameaças:** superfície mapeada acima contra o catálogo; linhas sem superfície (upload, autenticação, banco, pagamento, multi-tenant) são N/A por superfície inexistente, não por improbabilidade.
- **A58 ASVS por risco:** nível proporcional a servidor local somente-leitura sem dado pessoal; controles de validação/saída/rate limit cobertos por teste.
- **A59 LLM/agente/MCP:** prompt injection tratada em M4; nenhuma tool executa ação, escreve estado ou acessa rede — agência zero por desenho; instruções do servidor mandam tratar a saída como dado e nunca cravar a projeção.
- **A60 KEV ∩ inventário:** dependências pinadas e auditadas no CI (pip-audit/Trivy/Socket); inventário no SBOM gerado a cada push.
- **A61 SLSA/proveniência:** build reproduzível a partir do fonte público; SBOM no CI; sem artefato binário distribuído (N/A release assinada nesta versão).
- **A62 superfícies:** cloud/K8s/IoT/mobile/desktop inexistentes; única superfície web é a demo estática do Pages (CSP + ZAP).
- **A63 humano:** CODEOWNERS exige revisão do mantenedor em workflows e `data/`; PVR para reporte privado; sem segredo para vazar por engenharia social.
- **A64 detecção/resposta exercitada:** INCIDENT-RESPONSE.md com cenários (base adulterada, dependência comprometida, canário disparado); uptime da demo monitorado por workflow.

## Riscos residuais nomeados

| Risco | Tratamento |
|---|---|
| Decreto de 2027 sai e a base fica velha | `piso_vigente` alerta em data de 2027; atualização versionada com a fonte do decreto (`scripts/update_snapshot.py`) |
| Canário A49 plantado em 16/12/2026 | URL https://wu00weu2uxbjbz2wsmq6hqb1e.canarytokens.com/ no README e aqui; trava `canary-trava` confere sem acessar |
| Modelo consumidor ignora o status e crava a projeção | `como_citar` + aviso em toda resposta reduzem, não eliminam — limite honesto documentado no README |

## Canário A49

Canary token (web bug) A49 plantado em 16/12/2026 — tripwire de detecção: https://canarytokens.com/traffic/stuff/tags/6oxzm7bk2p8wp14y81m6uje22/submit.aspx (URL nunca acessada pela manutenção; o workflow `canary-trava.yml` confere a presença nos dois arquivos e falha se ela sumir em silêncio).
