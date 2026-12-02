# Protocolo de avaliação do projeto — AMS (Assistente de Manutenção Segura)

**Projeto:** AMS · Assistente de Manutenção Segura · **Autor:** Daniel Barbosa Martins

Este documento declara, ANTES de qualquer resultado, como este projeto será julgado. Ele é
normativo: a entrega final da D3, o Contrato de Entrada da D4 e as decisões de melhoria das
disciplinas seguintes passam por aqui.

## 1. Métrica primária

**`acerto_da_decisao`** — proporção de casos em que a decisão do agente (`seguir_operando` /
`inspecionar_antes_de_operar` / `parar_para_manutencao`) é igual à ação rotulada como correta,
sobre o conjunto de avaliação (item 4): `acertos / total_de_casos`. É a métrica que alimenta
toda a comparação estatística executada (Laboratórios 05 e 06, `acertos.csv`).

Valor de hoje (60 casos, `docsdisciplinas/AO1/casos-ams-60.csv`): Variante A (baseline do D2-06,
sem alteração) = 34/60 = **0,5667**; Variante B (baseline + regra de `horas_desde_manutencao`,
seção 5) = 37/60 = **0,6167**.

Esta métrica de decisão completa (3 classes) é distinta da métrica de PEAS declarada no
`agent-spec.md` (`recallFalha`, seção 4 dele) — que mede só se o agente reconhece risco em casos
de falha real, não se acerta o grau exato. As duas convivem neste protocolo: `acerto_da_decisao`
é a métrica primária da comparação estatística (porque é sobre ela que rodam os testes pareados);
`recallFalha` é a métrica de qualidade de domínio (item 2).

## 2. Métricas secundárias

- **Custo por caso:** hoje, zero/desprezível — o agente das duas variantes é 100% baseado em
  regras determinísticas (`src/ams/baseline.py` + `docsdisciplinas/AO1/variantes.py`), sem
  chamada a LLM nem a serviço externo. Quando o projeto incorporar chamada de modelo de
  linguagem (fases seguintes do curso), o custo por caso passa a ser tokens de entrada + saída
  pela tabela de preços do provedor, e esta seção será atualizada.
- **Latência (p50/p95):** medida sobre 1.800 invocações por variante (30 repetições × 60 casos,
  `time.perf_counter()`, script `docsdisciplinas/AO1/ao1.py`, saída em `latencias.json`).
  Variante A: p50 = 0,0007 ms, p95 = 0,0014 ms (razão p95/p50 = 2,13×). Variante B: p50 = 0,0005 ms,
  p95 = 0,0014 ms (razão p95/p50 = 3,08×). Os valores absolutos são triviais porque não há chamada
  de rede hoje; a análise de percentis (notebook `03-estatistica.ipynb`, seção 2.4) já está
  pronta para quando a latência passar a ter uma cauda relevante (chamada a LLM).
- **Qualidade específica do domínio — `recallFalha` e `custoBloqueioIndevido`** (`agent-spec.md`,
  seção 1): sobre os mesmos 60 casos, Variante A tem `recallFalha = 0,7857` (22/28 falhas reais
  reconhecidas) e `custoBloqueioIndevido = 0,0625` (2/32 bloqueios indevidos); Variante B tem
  `recallFalha = 0,9286` (26/28) com o MESMO `custoBloqueioIndevido = 0,0625` (2/32) — ou seja, a
  regra nova da Variante B melhora o reconhecimento de risco sem piorar o custo de bloqueio
  indevido, e cruza o limiar de sucesso `recallFalha ≥ 0,90` declarado no `agent-spec.md`. Este é
  um resultado mais favorável à Variante B do que a métrica de decisão completa (item 1) sozinha
  sugere — ver item 8 sobre o risco de olhar só uma métrica.

## 3. Unidade experimental e não determinismo — SEÇÃO OBRIGATÓRIA

- **A unidade experimental é o caso de teste.** Repetições da mesma entrada são combinadas numa
  métrica por caso antes de qualquer teste.
- **Como as repetições são combinadas** — média ou maioria — e quantas execuções por caso, com
  temperatura e semente declaradas.
- **Pseudorreplicação é falha fatal**: declarar 60 casos × 5 execuções como 300 observações infla
  os graus de liberdade e valida melhorias que são ruído.

Um caso, no AMS, é uma ordem de serviço (uma linha de `casos-ams-60.csv`): máquina + leitura de
sensores + data. O agente é **determinístico** (regras fixas, sem amostragem nem chamada a LLM) —
por isso cada caso é avaliado **uma única vez** por variante, sem necessidade de combinar
repetições por média/maioria; não há temperatura nem semente de geração para declarar porque não
há geração estocástica na decisão. A ÚNICA repetição que existe no projeto é a medição de
**latência** (30 repetições por caso, só para estimar p50/p95 — nunca tratada como observação
extra da métrica de acerto: são 60 observações de decisão, não 60×30).

**Independência dos casos — a ressalva honesta:** os casos NÃO são totalmente independentes entre
si. O agente carrega estado interno (`EstadoDaFrota`, janela de 7 dias) que conta falhas recentes
por família de máquina (`tipo_maquina`); a decisão de um caso pode depender do desfecho de casos
anteriores da mesma família, dentro da janela. Isso é modelado deliberadamente (é a observabilidade
parcial da seção 2 do `agent-spec.md`), mas significa que os 60 casos não são 60 sorteios
independentes e identicamente distribuídos — são uma sequência cronológica com dependência de
curto prazo dentro de cada família de máquina. O teste pareado (item 5) continua válido porque
compara as DUAS variantes sobre a MESMA sequência (a dependência afeta igualmente as duas
colunas), mas o intervalo de confiança por reamostragem (item 5/6) assume i.i.d. entre casos — uma
simplificação que superestima um pouco a precisão quando a dependência interna é forte. Isso entra
como risco de medição declarado no item 8.

## 4. Conjunto de avaliação

**Tamanho atual: 60 casos rotulados** (`docsdisciplinas/AO1/casos-ams-60.csv`): os 30 originais do
Laboratório 06 (D2) + 30 novos, extraídos do AI4I2020 bruto (`data/raw/ai4i2020.csv`) pelo script
`docsdisciplinas/AO1/gerar_casos_60.py` (amostragem estratificada, semente `60`, reprodutível,
metodologia documentada no cabeçalho do script). Distribuição: 32 `seguir_operando`, 14
`inspecionar_antes_de_operar`, 14 `parar_para_manutencao` (28 casos de falha real).

**Como foi construído:** estratificação deliberada para manter proporção alta de casos de falha
(bem acima da taxa natural de ~3,4% do AI4I2020), porque um conjunto amostrado aleatoriamente do
dataset bruto teria poucos casos de falha reais para avaliar `recallFalha` com algum poder. O
rótulo de severidade dos casos de falha (`inspecionar` vs. `parar`) foi atribuído por mim, com um
critério explícito baseado em vibração e temperatura (documentado no script de geração).

**Como será ampliado na D7:** o dataset bruto do AI4I2020 tem 10.000 registros; só ~60 foram
usados até aqui. A ampliação natural é repetir a mesma amostragem estratificada com um novo bloco
de linhas do bruto, preservando a proporção de rótulos, até atingir o tamanho que o item 6 deste
protocolo exigir para a melhoria mínima de interesse.

**Conjunto de espera:** **ainda não existe** um conjunto de espera (held-out) separado neste
projeto — risco declarado no item 8. O plano para a D7: reservar um bloco do AI4I2020 bruto ainda
não amostrado (mais de 9.900 linhas disponíveis) como conjunto de espera, só aberto depois da
escolha final de variante.

**Como se evita vazamento — a ressalva honesta:** a regra da Variante B (`horas_desde_manutencao
>= 400h`, seção 5) foi desenhada **observando os erros do baseline sobre os mesmos 30 casos
originais** (a análise `analise.md` da D2, que identificou M17–M23 como falsos negativos
associados a tempo alto sem manutenção). Isso é, estritamente, um grau de ajuste olhando o
conjunto de avaliação — não um vazamento do tipo "testei 20 limiares e escolhi o que deu melhor
p-valor", mas também não é cego. Risco e mitigação estão declarados no item 8.

## 5. Procedimento de comparação

Comparação **pareada**: as duas variantes rodam sobre os MESMOS 60 casos, na mesma ordem
cronológica (Laboratório 06, `docsdisciplinas/D3-06-comparar-versoes/lab-06-comparar-versoes/`).
Teste: **binomial exato** sobre os pares discordantes (o kit escolhe automaticamente entre exato e
aproximado conforme o número de discordantes — abaixo de 25, o exato; aqui, 5 discordantes,
exato). Significância 5%, bilateral. Tamanho de efeito reportado em pontos percentuais; intervalo
de confiança da **diferença** (não dois intervalos separados) por reamostragem (10.000
repetições, semente `20260901`, nível 95%).

**Resultado executado:** tabela de contingência 33/1/4/22 (ambos acertam / só A / só B / ambos
erram); 5 pares discordantes (4 a favor de B, 1 a favor de A); teste binomial exato, p = 0,3750;
diferença observada +5,00 pp a favor de B; intervalo da diferença [-1,67; +11,67] pp — **inclui o
zero**.

## 6. Tamanho de amostra necessário

Com o kit da disciplina (`comum/amostra.py`, pacote D3-05, `casos_para_diferenca`), poder 80%,
significância 5%, taxa de base = taxa da Variante A hoje (0,5667):

- melhoria de **+5 pp** (a mesma ordem de grandeza da diferença observada): **460 casos
  pareados** (ou 1.516 por versão / 3.032 avaliações no desenho não pareado — economia de 84,8%
  com o pareamento);
- melhoria de **+10 pp**: **116 casos pareados** (370 por versão / 740 avaliações não pareado).

**Implicação:** com os 60 casos atuais, só tenho poder para afirmar com confiança melhorias
grandes (de dois dígitos em pontos percentuais) — é exatamente por isso que a diferença de +5 pp
observada entre as variantes "não se distingue do acaso" (item 5). Para validar estatisticamente
uma melhoria do tamanho que a Variante B de fato entrega na métrica de decisão completa, o
conjunto precisa crescer para a casa das centenas de casos . Vale notar, porém,
que a métrica de domínio `recallFalha` (item 2) já mostra uma melhoria grande e unidirecional
(0,7857 → 0,9286, sem piora de custo) que o `acerto_da_decisao` sozinho dilui.

## 7. Critério de decisão

A versão nova substitui a atual quando a diferença pareada em `acerto_da_decisao` é favorável e o
intervalo de 95% da diferença NÃO inclui o zero, OU quando a métrica de domínio `recallFalha`
melhora sem piora de `custoBloqueioIndevido` E o conjunto crescer o suficiente para confirmar que
a diferença de `acerto_da_decisao` também deixa de incluir o zero.

Frase de conclusão no formato exigido: *"a Variante B acertou 3 casos líquidos a mais que a
Variante A na métrica de decisão completa (+5,00 pontos percentuais), com IC 95% de [-1,67; +11,67]
por reamostragem, sobre 60 casos pareados (30 do Laboratório 06 da D2 + 30 extraídos do AI4I2020
bruto, amostragem estratificada); com esta amostra a diferença não se distingue do acaso — não
troco de versão com base só nesta métrica, mas a melhoria consistente de `recallFalha` (0,7857 →
0,9286, sem piora de custo de bloqueio indevido) é um sinal forte o bastante para justificar
ampliar o conjunto rotulado (item 6) antes da decisão final."*

## 8. Riscos de medição conhecidos

- **Variantes tímidas:** não se aplica aqui — a Variante B muda uma fonte de sinal (não um
  parâmetro cosmético), conforme documentado em `variantes.py`. O risco que SE aplica é o oposto:
  a diferença real pode ser maior do que os 60 casos conseguem enxergar (item 6).
- **Vazamento parcial no desenho da Variante B:** a regra nova foi desenhada observando os erros
  do baseline nos 30 casos originais (item 4) — não é um ajuste cego. Mitigação: o resultado
  reportado nunca usa threshold otimizado por busca sobre os 60 casos atuais; o limiar (400h) veio
  da leitura qualitativa da análise da D2, não de uma varredura de valores sobre o conjunto de
  avaliação. Ainda assim, a confirmação definitiva da melhoria deve vir de um conjunto de espera
  (item 4) que a Variante B nunca influenciou.
- **Conjunto de espera inexistente:** declarado no item 4 — risco em aberto até a D7.
- **Dependência entre casos (não i.i.d.):** o estado interno (`EstadoDaFrota`) liga decisões de
  casos próximos da mesma família de máquina (item 3) — o intervalo por reamostragem assume
  observações independentes e pode estar levemente otimista quanto à precisão.
- **Pseudorreplicação:** o número de observações de qualquer teste estatístico é o número de
  CASOS (60), nunca 60 × repetições de latência (1.800).
- **Latência por média:** reportada por p50/p95 (item 2); a média só aparece no notebook para
  mostrar por que não é usada como métrica de SLA.
- **Rotulador único:** todos os 60 rótulos (incluindo o critério de severidade dos 30 novos casos)
  vieram de mim — não há segunda rotulagem independente para medir discordância entre
  avaliadores. Risco de viés de rotulagem não medido.
- **Comparações múltiplas:** hoje comparo só 2 variantes (A e B) — sem correção necessária. Se o
  número de variantes testadas crescer nas próximas disciplinas, a correção (ex.: Bonferroni)
  entra no procedimento do item 5 antes de qualquer novo teste.
- **Métrica primária esconde ganho de domínio:** a diferença em `acerto_da_decisao` (item 1,
  indistinguível do acaso) é menos otimista que a diferença em `recallFalha` (item 2, melhoria
  grande e consistente) — decidir olhando só uma das duas métricas dá conclusões diferentes; por
  isso este protocolo reporta as duas, lado a lado, em vez de uma só.
