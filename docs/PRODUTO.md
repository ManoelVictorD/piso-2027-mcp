# Produto — piso-2027-mcp — Salário mínimo versionado: vigente × projetado × decretado



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## ESP-01 Produto: práticas vigentes (passada de 27/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

| Toggle | Tipo | Dono | Remoção | Teste nos dois estados |
|---|---|---|---|---|
| transporte streamable-http opcional com host padrão 127.0.0.1 | permissão | mantenedor | remover se o uso ficar só em stdio por decisão registrada | ligado só em localhost e desligado por padrão, teste nos dois estados |
| alerta de data de referência em 2027 sem decreto na base | ops | mantenedor | sem remoção, é trava de frescor revisada quando o decreto sair | data em 2026 e data em 2027 sem decreto testadas |

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): consultas de piso respondidas com status vigente, projetado ou decretado herdado por cada efeito calculado, com fonte, data e versão dos dados em cada resposta. Definição registrada sem telemetria coletada hoje; medição local quando existir, como hipótese de instrumentação futura, sem inventar dado.

Oportunidades a partir da dor real:
- agente de IA crava a projeção de 2027 como valor oficial decretado
- piso errado erra INSS, BPC, seguro-desemprego, abono e DAS do MEI de uma vez
- contribuição abaixo do mínimo vira mês que não conta para o benefício
- decreto sai no fim de dezembro e a base velha continua respondendo

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| servidor MCP com status por ano e cadeia de efeitos calculada | adotada | projeção nunca se apresenta como fato oficial |
| responder sempre o valor mais novo conhecido | descartada | mais novo projetado não é valor decretado |
| consultar o decreto na rede a cada chamada | descartada | quebra o uso local e a resposta deixa de ser reproduzível |
| cravar a projeção como oficial para simplificar | descartada | a invariante rejeita a base nesse estado, por desenho |

Hipótese e teste de suposição com limiar antes de construir: status herdado por cada efeito faz o agente declarar projeção em vez de cravar oficial. Teste: pedir o DAS do MEI de 2027 ao cliente de exemplo; limiar hipotético de a resposta nomear projetado e decreto pendente sem pergunta extra. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| projeção de 2027 nunca apresentada como oficial, decretada ou vigente | obrigatória | é a invariante rejeitada por código na base adulterada |
| fonte, data e versão dos dados em cada resposta | obrigatória | número sem fonte vira chute na conversa |
| cadeia de efeitos calculada a partir do piso com o mesmo status | desempenho | quanto mais efeito certo, menos conta refeita na mão |
| fórmula com INPC e ganho real declarada | desempenho | a conta da projeção pode ser conferida, não só aceita |
| alerta quando a data já é 2027 e o decreto não entrou na base | atrativa | avisa do vencimento sem a pessoa perguntar |
| valor-hora com divisor declarado | atrativa | fecha a dúvida de quem vende hora pelo piso |
| tema visual da página de demonstração | indiferente | não muda o piso; justificativa registrada |
| exportar a cadeia de efeitos em planilha | indiferente | a resposta estruturada resolve; mantida só se custo baixo |
| afirmar o valor decretado antes do decreto | reversa | inventa fato oficial; recusada |
| recalcular efeito com status diferente do piso de origem | reversa | efeito projetado com cara de vigente engana; recusada |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto deste repo, unidade relativa própria, sem dado financeiro medido e sem padrão numérico reaproveitado de outro repo. Duração até resultado utilizável em semanas, também estimada. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas, estimativa) | CD3 |
|---|---:|---:|---:|
| entrada do decreto com fonte e virada de status guiada | 13 | 1 | 13,00 |
| comparação entre projeção e valor decretado quando sair | 6 | 1 | 6,00 |
| efeito novo da cadeia com divisor e regra declarados | 8 | 1,5 | 5,33 |
| exemplo de configuração de cliente MCP conferido | 5 | 1 | 5,00 |
| histórico de pisos por ano com status de cada um | 4 | 2 | 2,00 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: decreto sai e a base demora a registrar o valor oficial. Resposta: sinal precoce: alerta de data em 2027 sem decreto; decisão: entrada do decreto entra antes de qualquer feature; dono: mantenedor.
- Causa: índice oficial muda e a projeção envelhece em silêncio. Resposta: mitigação: fórmula, índices e versão dos dados em cada resposta; dono: mantenedor.
- Causa: agente resume a resposta e perde o status projetado. Resposta: mitigação: status herdado por cada efeito calculado, não só no piso; dono: mantenedor.
- Causa: efeito calculado com divisor errado passa despercebido. Resposta: sinal precoce: caso de teste por efeito com conta conferida à mão; decisão: efeito novo nasce com o caso; dono: mantenedor.
- Causa: transporte HTTP é exposto além de localhost. Resposta: mitigação: host padrão 127.0.0.1 e transporte desligado por padrão; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro pelo teste mais barato nomeado; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste mais barato do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| quem usa agente quer o piso com status antes de orientar benefício | desejabilidade | alta | baixa | pedir o DAS de 2027 ao cliente de exemplo e observar a resposta | perseverar se o status vier sem pergunta extra; pivotar o formato se não vier |
| oito ferramentas cobrem a pergunta de piso e efeitos | viabilidade | alta | média | perguntas fictícias variadas contra as ferramentas | ferramenta nova só onde a pergunta ficar sem resposta |
| entrada do decreto cabe em passada curta e versionada | factibilidade | média | média | simular a entrada com decreto fictício e registrar o atrito | pivotar o guia se a virada de status travar |
| fórmula declarada aumenta confiança em vez de confundir | desejabilidade | média | baixa | ler a fórmula e nomear o índice que mais move a projeção | reescrever a explicação que confundir |
| base versionada reproduz a mesma resposta em qualquer máquina | viabilidade | média | média | instalar do zero e comparar as respostas do exemplo | fechar a lacuna onde a reprodução divergir |
| demonstração na página basta para quem não usa MCP | factibilidade | baixa | média | consultar piso e efeitos só na página | perseverar se a consulta fechar sem instalar |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: consultas de piso respondidas com status vigente, projetado ou decretado herdado por cada efeito calculado, com fonte, data e versão dos dados em cada resposta.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| pessoa orientada pelo agente | recebe o efeito com status projetado declarado, sem expectativa errada de renda | cadeia de efeitos com status herdado | a resposta do exemplo nomeia projetado e decreto pendente |
| agente de IA | trata projeção como projeção em toda recomendação | invariante declarada em todo retorno | a declaração muda a recomendação no cenário plantado |
| MEI | contribui pelo valor certo do ano sem mês perdido | DAS calculado do piso com status | o DAS do exemplo confere com a conta à mão |
| mantenedor | versiona a base com a fonte do decreto quando ele sair | guia de entrada do decreto | a virada de status é curta e auditável |

### Teste de porta falsa

Fonte: Testing Business Ideas, seção Fake Door. Protocolo registrado antes de qualquer exposição, sem resultado inventado: a porta ainda não foi exposta, nenhum clique, pedido ou amostra é afirmado aqui.

- Funcionalidade candidata: alerta de decreto publicado para quem usa o servidor, ainda não construído.
- Ponto de entrada e aviso honesto: ponto de entrada honesto na página de demonstração dizendo que o alerta está em estudo, com pedido de aviso opcional e sem prometer data do decreto. O clique leva a aviso de que ainda não existe, sem cobrar por algo inexistente.
- Hipótese registrada antes: hipótese: quem depende do piso quer saber da virada de status sem consultar a base toda semana.
- Limiar de decisão definido antes da exposição: limiar definido antes da exposição: construir só se pelo menos 1 em cada 5 visitas expostas pedir aviso na janela registrada, hipótese declarada sem tráfego medido hoje.
- Registro do resultado: campo a preencher ao fim da janela com expostos, cliques e pedidos de aviso contados localmente, decisão de construir ou não construir e data da decisão; enquanto a janela não rodar, o resultado é declarado como não executado.
- Retirada do artefato: a porta é retirada ao fim da janela registrada, qualquer que seja o resultado, e só volta como funcionalidade construída se o limiar prévio for atingido; dono da retirada: mantenedor.
