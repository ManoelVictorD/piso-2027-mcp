# Runbook: piso-2027-mcp

## Serviço
Servidor MCP em Python (`src/piso_2027_mcp/`, entrada `piso-2027-mcp` de
`piso_2027_mcp.__main__:main`) que serve o salário mínimo brasileiro com
status: 2026 vigente, 2027 projetado pela conta com decreto pendente, nunca
cravado como oficial. Cada resposta carrega fonte, data e versão dos dados
(`data/` e `src/piso_2027_mcp/snapshot.py`). Transporte local por stdio;
HTTP/SSE só em localhost. Sem segredos, sem persistência e sem dado
pessoal: nenhuma tool aceita CPF, nome ou empresa. Demo em
https://manoelvictord.github.io/piso-2027-mcp/ .

## Subida
1. Ambiente Python 3.12 ou maior: instalar dependências pinadas de
   `requirements.txt` e `requirements-dev.txt`.
2. Rodar a suíte (`pytest`, configurada em `pyproject.toml`) e o lint
   Python do workflow `lint-python.yml` localmente quando possível.
3. Subir o servidor pelo comando `piso-2027-mcp` e conferir a listagem de
   tools no cliente MCP antes de anunciar versão nova.
4. Demo pelo workflow `pages.yml`, release pelo `release.yml`. Atualizar
   dado exige nova versão do snapshot com fonte e data, nunca edição solta
   de número.

## Verificação de saúde
- `uptime.yml` verde para a demo e CI (`ci.yml`) verde para o servidor.
- Consulta de fumaça: salário vigente retorna status vigente com fonte e
  data; 2027 retorna projetado com decreto pendente, jamais oficial.
- Cadeia de efeitos coerente: piso do INSS/BPC, DAS-MEI de 5% e valor-hora
  com divisor 210 batem com a fórmula documentada.
- Limiar do SLO (`docs/SLO.md`) para servidor MCP do salário mínimo: orçamento de erro mensal de 1% das
  verificações de uptime de `piso-2027-mcp`.

## Sintomas e diagnóstico
- Valor sem fonte, data ou versão: defeito bloqueante. Inspecionar
  `src/piso_2027_mcp/tools.py` e `snapshot.py`; rodar `pytest tests/` e
  conferir o snapshot em `data/`.
- 2027 aparecendo como oficial: tratar como incidente de dado. Conferir o
  status no snapshot e a invariante em `src/piso_2027_mcp/validation.py`;
  corrigir dado e teste juntos.
- Tool recusando entrada válida ou aceitando campo extra: validação é
  `extra="forbid"` por desenho; conferir `validation.py` e os testes de
  entrada antes de afrouxar qualquer regra.
- Resposta lenta ou cortada: rate limit em `rate_limit.py` e teto de
  resposta são controles intencionais; medir antes de elevar limite.
- Saída com instrução embutida vinda de dado: sanitização em
  `sanitize.py` marca saída como dado; rodar também o workflow
  `adversarial-ia.yml` localmente pelos testes equivalentes.

## Mitigação
- Dado errado publicado: corrigir snapshot com fonte oficial, subir versão
  dos dados e registrar no `CHANGELOG.md`; se a correção demorar, retirar
  a demo do ar antes de deixar número errado circulando como oficial.
- Nunca aceitar decreto, índice ou fórmula de memória: só fonte nomeada
  com data entra no snapshot.

## Rollback
Seguir `docs/ROLLBACK.md`: voltar para a última tag boa (servidor e demo),
verificar tools, console da demo e suíte no commit restaurado, registrar
causa no `CHANGELOG.md`.

## Escalação e contato
Responsável por `piso-2027-mcp`: Manoel Victor Duarte. Segurança: Private Vulnerability
Reporting ou victorduarterabelo@gmail.com, resposta inicial em até 7 dias
(`SECURITY.md`). Uso e dúvida de dado: issue com template citando fonte e
data questionadas.

## Pós-incidente
Causa, impacto, correção e trava nova na mesma passada em `piso-2027-mcp`; incidente de dado
registra fonte, versão do snapshot afetada e o teste que impede repetição.
