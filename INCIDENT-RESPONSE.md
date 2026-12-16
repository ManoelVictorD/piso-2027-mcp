# Plano de resposta a incidente — piso-2027-mcp

Responsável: Manoel Victor Duarte (mantenedor). Canal privado: Private Vulnerability Reporting do repositório ou victorduarterabelo@gmail.com.

## Cenários e primeira ação

1. **Base servindo projeção como oficial** (status errado em `data/snapshot.json`): corrigir a base na mesma passada, versionar (`scripts/update_snapshot.py`), rodar `check_data.py` + testes de invariante, publicar e registrar no CHANGELOG o que foi servido e por quanto tempo. A invariante de carga deve ter barrado — se não barrou, a falha vira teste novo antes do fechamento.
2. **Decreto publicado e base desatualizada:** atualizar a base com a fonte do decreto (2027 decretado/vigente, `oficial:true`), sincronizar a demo e anunciar a nova versão da base.
3. **Dependência comprometida (CVE/MAL-*):** pin corrigido ou remoção, CI completo verde, nota no CHANGELOG; se a versão afetada foi distribuída, aviso no README.
4. **Canário A49 disparado** (quando plantado): tratar como sondagem — revisar acessos, issues, PRs e histórico recente; rotacionar qualquer credencial que porventura exista no ambiente (o repo não guarda nenhuma).
5. **Demo Pages comprometida/defaced:** republicar a partir da `main` verificada, conferir CSP/security.txt ao vivo e o console silencioso.

## Regras

- Nada é declarado resolvido sem re-verificação com evidência (teste/CI/leitura ao vivo).
- Segredo nunca é "apagado e esquecido": se algo vazar, rotaciona-se na origem e o histórico é tratado como comprometido.
- Pós-incidente: causa raiz e controle novo entram no THREAT-MODEL e na matriz de testes na mesma passada.
