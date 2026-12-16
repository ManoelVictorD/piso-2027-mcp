# Changelog — piso-2027-mcp

## Não lançado

- Correções da auditoria quíntupla de 16/12/2026: sanitização M4 também no caminho principal (`_ok` recursivo), snapshot com esquema fechado e rejeição de texto-instrução, demo escapando todo campo do snapshot, HTTP fail-closed em loopback também em `server.run()`, trava de canário estrita (ressalva não passa), `docs/architecture.md`, matriz de 40 camadas e 89 testes.

## 1.0.0 — 2026-12-16

- Nascimento no lote GitHub 16/12/2026 (ideia aprovada pelo Manoel em 14/12/2026 às 18:00, painel row 3802).
- Base versionada `2026.12.16`: 2026 R$ 1.621 vigente; 2027 R$ 1.743 projetado pela conta (INPC de 4,89% + ganho real), decreto pendente — invariante testada de que a projeção nunca é servida como oficial.
- 8 tools MCP (stdio, SSE e Streamable HTTP em localhost): piso por ano, vigente na data, projeção 2027, fórmula, cadeia de efeitos (INSS/BPC, seguro-desemprego, abono, DAS-MEI 5% R$ 81,05 → 87,15, carnê 11%/20%, hora com divisor 210), comparação, simulação percentual e info da base — fonte, data e versão em cada resposta.
- Demo no GitHub Pages com identidade própria (diário do piso) sobre a mesma base.
- Baseline completa: validação M1, rate limit M2, teto M3, sanitização M4, CI bloqueante, THREAT-MODEL A57–A64, matriz de testes A65. Ressalva nomeada: canário A49 pendente após 1 tentativa de geração sem retorno confirmado (ver README/THREAT-MODEL).
