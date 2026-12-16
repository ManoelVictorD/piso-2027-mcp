# Base de dados — piso-2027-mcp

- `snapshot.json` — base versionada única (versão `2026.12.16`): anos com valor em centavos, status (`vigente`/`projetado`/`decretado`), `oficial` e `decreto_pendente`; fórmula da projeção (INPC de 4,89% + ganho real); definições dos 7 efeitos calculados. Fonte e data registradas no próprio arquivo.
- `snapshot.meta.json` — metadados da versão (totais, fontes, invariante, diff).
- A demo do Pages serve cópia idêntica em `docs/data/snapshot.json` (`scripts/sync_demo_data.py`, conferido no CI).

## Invariante

2027 (R$ 1.743) é **projetado com decreto pendente, nunca oficial**. `validar_snapshot` rejeita qualquer base que quebre isso. Quando o decreto sair: atualize 2027 para decretado/vigente com a fonte do decreto, versione com `scripts/update_snapshot.py`, valide com `scripts/check_data.py` e sincronize a demo.
