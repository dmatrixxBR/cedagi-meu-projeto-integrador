# Caso de uso: sumarização de prontuários para análise de autorizações

## 1. Descrição

O sistema recebe uma solicitação de autorização acompanhada de um prontuário com aproximadamente 2 a 30 páginas. Um modelo de linguagem (LLM) produz um resumo conciso, estruturado e rastreável para apoiar a análise de um profissional. O resumo deve destacar informações relevantes ao caso, apontar lacunas ou contradições e permitir que o analista confira cada afirmação no documento de origem.

O cenário prevê cerca de 8.000 solicitações por dia, com maior concentração pela manhã, e resposta em menos de 10 segundos. A equipe disponível tem dois desenvolvedores e não conta com profissional dedicado de infraestrutura. O LLM é uma ferramenta de apoio: a decisão de autorizar, negar ou pedir informações adicionais continua sob responsabilidade humana.

A saída deve evitar inferências clínicas não sustentadas pelo prontuário. Recomenda-se apresentar referências às páginas ou trechos usados, sinalizar incerteza e encaminhar casos incompletos, contraditórios ou fora do padrão para revisão humana. A métrica de latência deve ser definida como ponta a ponta, idealmente acompanhada por percentis, como p95, e não apenas pela média.

## 2. Premissas e limites da análise

- O prontuário contém dados pessoais sensíveis referentes à saúde. A LGPD exige uma hipótese legal aplicável ao tratamento de dados sensíveis; a escolha depende da finalidade, dos papéis das partes e dos fatos concretos. Não se presume que consentimento seja sempre necessário nem que a hipótese de tutela da saúde se aplique automaticamente a uma análise de autorização.
- A avaliação abaixo é arquitetural, não um parecer jurídico. O controlador, com seu jurídico e encarregado de dados, deve validar a base legal, transparência, contratos, retenção, compartilhamentos, transferências internacionais e necessidade de relatório de impacto.
- A localização em uma região brasileira reduz incerteza sobre onde certos dados são processados, mas não garante, por si só, conformidade com a LGPD. É necessário verificar também logs, telemetria, suporte, backups, subprocessadores, plano de controle e eventual roteamento para outras regiões.
- “API pública” significa aqui um endpoint de modelo operado por um provedor, sem compromisso confirmado de processamento exclusivamente no Brasil. “Nuvem com região no Brasil” significa um serviço gerenciado com inferência regional no Brasil e controles de residência contratados. A oferta concreta precisa ser confirmada para cada modelo e recurso.
- Custos variam com modelo, tokens de entrada e saída, OCR, retentativas, filtros, volume e capacidade reservada. Sem a distribuição de páginas/tokens e de solicitações por hora, não é possível determinar o custo médio real nem a capacidade de pico.
- As estimativas de pessoas abaixo são ordens de grandeza para operação técnica contínua, expressas em equivalentes de tempo integral (FTE). Não incluem o trabalho clínico, jurídico ou de segurança necessário à implantação e à governança.

## 3. Eixos de avaliação

1. **LGPD e governança:** possibilidade de limitar o tratamento e demonstrar controles, sem confundir residência dos dados com conformidade.
2. **Custo por caso e no pico:** custo variável de inferência versus custo fixo de capacidade, além do efeito da concentração matinal.
3. **Qualidade da sumarização:** fidelidade, cobertura de fatos relevantes, rastreabilidade, tratamento de contradições e desempenho em documentos longos. A qualidade não pode ser inferida apenas pelo tamanho ou reputação do modelo; precisa de avaliação com prontuários representativos e protegidos.
4. **Operação e pessoas:** esforço para manter disponibilidade, segurança, observabilidade, atualização do modelo e capacidade. A contagem é indicativa e deve ser validada com o provedor e um piloto.

## 4. Opções

### Opção A: API pública de LLM

**LGPD.** É a opção que exige maior escrutínio sobre destino e uso dos dados. Antes de enviar prontuários identificáveis, é necessário confirmar contrato de operador, finalidade, retenção e exclusão, uso para treinamento, acesso humano, subprocessadores, controles de segurança e mecanismo válido para eventual transferência internacional. Desidentificar ou pseudonimizar pode reduzir exposição, mas não torna automaticamente os dados anônimos.

**Custo por caso e pico.** Normalmente é cobrada por tokens processados, então o custo marginal cresce com a extensão do prontuário e do resumo. Não há valor único por caso sem escolher provedor, modelo e volume de tokens. A capacidade pode escalar com o serviço, mas limites de requisição, filas e latência em horários concorridos precisam ser testados. Retries também podem aumentar a fatura.

**Qualidade.** Pode oferecer acesso simples a modelos de alto desempenho e boa compreensão de texto longo. Isso é uma possibilidade, não garantia: abreviações, tabelas, documentos digitalizados e contradições clínicas precisam ser avaliados no conjunto real. Deve-se comparar modelos por fidelidade e omissões, não apenas por fluência.

**Pessoas e esforço operacional.** Aproximadamente **0,1–0,25 FTE técnico** para integração, monitoramento e gestão de mudanças, distribuído entre os dois desenvolvedores, com apoio pontual de segurança e jurídico. A operação de infraestrutura é baixa, mas a revisão contratual e de privacidade pode ser significativa.

**Pontos fortes.** Menor esforço de infraestrutura, implantação rápida e cobrança alinhada ao uso.

**Pontos fracos.** Maior dependência do provedor, incerteza sobre jurisdição e tratamento se os compromissos forem insuficientes, e custos sujeitos ao volume de tokens.

**Argumento a favor.** É a forma mais rápida de testar se a sumarização reduz o tempo de análise, desde que o piloto use dados sintéticos ou adequadamente protegidos e que o fornecedor passe pela avaliação de privacidade antes de receber dados reais.

### Opção B: serviço gerenciado em nuvem com região no Brasil

**LGPD.** Oferece melhor controle sobre residência quando o modelo e o fluxo de inferência estão efetivamente na região brasileira. Ainda é necessário validar a base legal para dados sensíveis, contrato e instruções ao operador, retenção, registros, subprocessadores, transferências e a localização dos serviços auxiliares. “Região Brasil” não basta como evidência isolada de conformidade.

**Custo por caso e pico.** Serviços gerenciados costumam combinar cobrança por token com a possibilidade de escalar capacidade. Isso tende a se ajustar melhor a uma demanda variável do que manter GPUs próprias ligadas o tempo todo, mas o pico pode exigir quotas, limites de concorrência ou capacidade provisionada. Como referência concreta, a página oficial de preços do Amazon Bedrock lista o modelo Ministral 8B 3.0 na região América do Sul (São Paulo) a **US$ 0,18 por milhão de tokens de entrada e US$ 0,18 por milhão de tokens de saída**. Com uma hipótese ilustrativa de 10.000 tokens de entrada e 1.000 de saída por caso, a inferência custa cerca de **US$ 0,00198 por caso**, ou **US$ 15,84 para 8.000 casos**. Se a entrada tiver 50.000 tokens, mantendo 1.000 de saída, o custo ilustrativo passa a **US$ 0,00918 por caso**, ou **US$ 73,44 para 8.000 casos**. São somente custos de tokens, antes de impostos, câmbio, OCR, rede, filtros e outros serviços; não são cotação nem previsão do custo real. O custo mensal pode ser estimado multiplicando o custo medido por caso pelo número efetivo de dias e casos.

**Qualidade.** Pode oferecer modelos de diferentes portes e preços em uma plataforma operacionalmente integrada. É necessário medir se um modelo menor atende à qualidade clínica-documental exigida; se não atender, comparar um modelo maior e seu custo. Avaliar também documentos de 30 páginas e o p95 de latência sob carga matinal.

**Pessoas e esforço operacional.** Aproximadamente **0,25–0,5 FTE técnico**, com responsabilidade compartilhada entre desenvolvimento e operação do provedor. Ainda será necessário cuidar de identidade e acesso, rede, monitoramento, limites de custo, implantação, resposta a incidentes e revisão de mudanças.

**Pontos fortes.** Bom equilíbrio potencial entre residência, elasticidade, baixo investimento inicial em hardware e custo variável. A região de São Paulo tem modelos com cobrança por tokens publicados.

**Pontos fracos.** O custo pode variar bastante com o tamanho do prontuário; configuração regional e dependências podem não cobrir todos os componentes; permanece dependência do provedor e da disponibilidade do modelo.

**Argumento a favor.** É a alternativa mais alinhada às restrições atuais: pode manter a inferência em uma região brasileira, absorver picos sem a equipe operar GPUs e preservar cobrança proporcional ao volume. A recomendação depende de confirmar residência de ponta a ponta, contrato e desempenho real.

### Opção C: nuvem privada dedicada

**LGPD.** Uma infraestrutura dedicada pode ampliar isolamento, controle de rede, chaves e políticas de retenção. Isso reduz algumas exposições compartilhadas, mas não elimina obrigações legais nem torna o fornecedor neutro: se ele opera ou acessa dados, os papéis, instruções e garantias contratuais continuam relevantes. Também é preciso verificar a localização efetiva e os subprocessadores.

**Custo por caso e pico.** Predomina o custo fixo de capacidade reservada, licenças e suporte, exista ou não uso. O custo unitário pode cair com alta utilização, mas a ociosidade fora do pico da manhã pesa na média. O dimensionamento precisa atender às solicitações simultâneas e ao prazo de 10 segundos; capacidade dedicada pode oferecer mais previsibilidade, mediante custo e capacidade contratada. Uma cotação e um teste de carga são indispensáveis.

**Qualidade.** Pode hospedar um modelo selecionado e controlado pelo cliente, inclusive um modelo aberto, mas qualidade, contexto, atualizações e desempenho dependem da escolha e da configuração. A hospedagem dedicada, por si só, não melhora os resumos.

**Pessoas e esforço operacional.** Indicativamente **0,5–1 FTE de infraestrutura/SRE**, além dos desenvolvedores, ou uma equipe do fornecedor explicitamente contratada com níveis de serviço e responsabilidades claros. A equipe de dois desenvolvedores não deveria assumir sozinha a operação crítica sem cobertura.

**Pontos fortes.** Mais isolamento e previsibilidade de recursos, com maior controle sobre configuração e capacidade.

**Pontos fracos.** Custo fixo e compromisso financeiro maiores, risco de capacidade ociosa e dependência de suporte especializado para operar e responder a incidentes.

**Argumento a favor.** É atraente se a organização exigir isolamento dedicado ou previsibilidade de capacidade que não possam ser atendidos pelo serviço regional gerenciado, e se houver orçamento para operação profissional.

### Opção D: modelo aberto executado on-premises

**LGPD.** Permite manter os dados e a inferência dentro do ambiente controlado pela organização, sem enviar o prontuário a um endpoint externo. Isso pode reduzir exposição a terceiros, mas não dispensa base legal, controles de acesso, registros, retenção mínima, segurança, resposta a incidentes e governança. O risco operacional passa a recair diretamente sobre a organização.

**Custo por caso e pico.** O custo de inferência não aparece como cobrança por token, mas o custo total inclui GPUs, armazenamento, energia, redundância, rede, manutenção, implantação e horas de especialistas. A capacidade precisa ser adquirida para o pico da manhã; isso pode deixar recursos caros ociosos nos demais períodos. O custo por caso só é comparável depois de medir throughput e amortizar hardware e operação.

**Qualidade.** Há controle sobre versão e execução, possibilidade de ajuste e menor dependência de um serviço externo. Em contrapartida, o desempenho de modelos abertos em português, abreviações, documentos longos e sumarização fiel precisa ser comprovado. A equipe também assume avaliação, atualizações, segurança do modelo e otimização de inferência.

**Pessoas e esforço operacional.** Indicativamente **1–2 FTE entre infraestrutura/SRE e MLOps**, além dos desenvolvedores, para operação contínua, capacidade, atualizações, segurança e recuperação de falhas. A necessidade de plantão ou cobertura contratada eleva o esforço efetivo.

**Pontos fortes.** Maior controle direto sobre dados e execução; pode reduzir dependência de APIs externas em ambientes com capacidade e equipe já disponíveis.

**Pontos fracos.** Maior investimento inicial, operação mais complexa, dificuldade de escalar rapidamente e risco de não cumprir latência e disponibilidade sem especialistas e redundância.

**Argumento a favor.** Faz sentido quando a política institucional impede processamento externo, ou quando já existem GPUs, experiência de MLOps e capacidade de operação. Essas condições não aparecem no cenário informado.

## 5. Comparação resumida

| Opção | LGPD e controle | Custo médio / pico | Qualidade potencial | Esforço técnico indicativo | Adequação ao cenário |
|---|---|---|---|---|---|
| API pública | Mais dependente de contrato, retenção e transferências | Variável por tokens; picos e quotas a testar | Potencialmente alta; requer avaliação no domínio | 0,1–0,25 FTE | Alta para prova de conceito; condicionada para produção com prontuários reais |
| Nuvem gerenciada no Brasil | Melhor controle de residência se ponta a ponta confirmado; não garante conformidade sozinha | Variável por tokens; escala pode atender ao pico | A validar por modelo e conjunto de teste | 0,25–0,5 FTE | **Maior equilíbrio para produção, condicionado às validações** |
| Nuvem privada dedicada | Maior isolamento configurável, com obrigações contratuais mantidas | Alto componente fixo; capacidade previsível, mas pode ficar ociosa | Depende do modelo escolhido | 0,5–1 FTE ou operação contratada | Boa se isolamento/capacidade dedicada forem requisitos fortes e financiados |
| Aberto on-premises | Controle direto da execução; responsabilidade operacional interna | Alto custo fixo de hardware e operação; dimensionado para o pico | Depende de modelo, GPUs e competência de ajuste | 1–2 FTE | Baixa com dois desenvolvedores e sem equipe de infraestrutura |

As faixas de FTE são estimativas de planejamento, não requisitos universais. Uma oferta gerenciada com suporte operacional contratado pode reduzir a equipe interna; em contrapartida, isso deve estar explicitado no contrato e no plano de incidentes.

## 6. Recomendação

Recomenda-se **começar com um serviço gerenciado de LLM em nuvem na região de São Paulo**, em arquitetura que envie somente o texto estritamente necessário e não delegue decisões de autorização ao modelo. Essa opção parece a mais eficaz para o cenário porque combina uma opção de inferência regional, custo marginal que pode ser medido por caso e menor carga de infraestrutura para uma equipe sem especialista dedicado. A conclusão é condicional: região brasileira não equivale a conformidade e a disponibilidade do modelo/preço deve ser reconfirmada antes da contratação.

Antes de processar prontuários reais, executar estas validações:

1. **Jurídico e privacidade:** documentar finalidade e hipótese do art. 11 da LGPD; confirmar controlador e operador, contrato, retenção, uso para treinamento, subprocessadores, transferência internacional, transparência e procedimento para direitos dos titulares. Avaliar a necessidade de relatório de impacto e envolver o encarregado.
2. **Residência e segurança:** confirmar por escrito onde trafegam e são armazenados prompts, respostas, logs, backups e telemetria; limitar acesso; criptografar dados; reduzir retenção; registrar auditoria sem copiar conteúdo clínico desnecessário.
3. **Qualidade:** comparar pelo menos dois modelos com um conjunto de avaliação aprovado e protegido, revisado por analistas da área. Medir cobertura de fatos, omissões, contradições, afirmações sem suporte e necessidade de correção humana. Fazer revisão cega quando viável.
4. **Carga e latência:** medir a distribuição real de solicitações por hora e tokens por documento; executar teste com os piores casos de 30 páginas e o pico esperado; medir p50/p95/p99, erros, filas e retentativas. Confirmar que a resposta ponta a ponta fica abaixo de 10 segundos no nível de serviço acordado.
5. **Custo real:** calcular custo com a distribuição observada de tokens e documentos, incluindo OCR, filtros, rede, logs e eventual capacidade provisionada. Definir orçamento, alertas, limites por caso e uma política de redução de contexto sem perder fatos relevantes.
6. **Supervisão humana:** exibir o resumo ao lado do prontuário, com referências às páginas ou trechos; permitir correção e rejeição; encaminhar baixa confiança, conflito ou falta de informação a uma fila humana; manter a decisão final com o analista.

Se a validação jurídica ou contratual reprovar a nuvem gerenciada regional, a alternativa seguinte é avaliar uma nuvem privada dedicada com equipe operacional contratada. O modelo aberto on-premises deve ser considerado somente se houver uma exigência de controle que justifique o investimento e recursos reais para operar GPUs e MLOps.

## 7. Referências

- Brasil. Lei nº 13.709/2018 (LGPD), em especial arts. 5º, 6º, 11, 33, 37, 38 e 46. [Texto compilado no Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13709compilado.htm).
- AWS. [Preços do Amazon Bedrock](https://aws.amazon.com/pt/bedrock/pricing/). Consulta em 05/12/2026. O exemplo de custo usa Ministral 8B 3.0, preços publicados por milhão de tokens na região América do Sul (São Paulo); valores sujeitos a alteração e à confirmação de disponibilidade/condições contratuais.
- Microsoft Azure. [Preços do Azure OpenAI](https://azure.microsoft.com/en-us/pricing/details/azure-openai/). A página informa que estimativas públicas podem variar conforme região, contrato e data; consultar a calculadora e obter cotação para comparar uma implantação específica.
