# Custo estimado do AMS

## 1. O que o projeto faz e carga esperada

O AMS avalia ordens de manutenção e recomenda uma decisão de prioridade. Não há
telemetria de usuários em produção; uso a projeção da folha D4-08 para comparar
opções. A tarifa de API abaixo é uma referência econômica de gpt-4.1 mini, não
uma afirmação de que o endpoint `/decidir` atual chama esse modelo.

## 2. Premissas

| Premissa | Valor adotado | Origem |
|---|---:|---|
| Requisições por dia | 2.000 | Folha D4-08: 1.000 usuários x 2 chamadas/dia x 1 chamada normal |
| Tokens de entrada por requisição | 2.000 | Tabela de preços N2, §4 |
| Tokens de saída por requisição | 500 | Tabela de preços N2, §4 |
| Dias de operação por mês | 30 | Premissa da tabela N2, §4 |
| Banco vetorial acumulado em um ano | 1 GB | Premissa de dimensionamento; ainda não medido |
| Objetos acumulados em um ano | 10 GB | Premissa de dimensionamento; ainda não medido |
| Tráfego de saída por mês | 10 GB | Premissa; não há medição de produção |
| Execução mensal da placa | 730 horas | Tabela N2, §4 |

Volume mensal de modelo: 60.000 requisições, 120 milhões de tokens de entrada
e 30 milhões de tokens de saída. A tabela foi compilada em 02/09/2026; usei as
datas indicadas em cada tarifa.

## 3. Cenários

### Cenário A — camadas gratuitas e desenvolvimento local

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| Modelo por API, cota gratuita | 15 a 20 requisições/dia | US$ 0 dentro da cota (tabela N2, compilada em 02/09/2026) | US$ 0 |
| Banco gerenciado | 1 GB-mês | US$ 0,33/GB-mês, piso de US$ 50/mês (referência 2026) | US$ 50 |
| Objetos em MinIO local | 10 GB-mês | Software livre; infraestrutura local não tarifada na tabela (02/09/2026) | US$ 0 de licença |
| API em localhost | 1 processo, sem SLA público | Software livre; máquina e energia excluídas (02/09/2026) | US$ 0 de licença |

Este não é um cenário gratuito de ponta a ponta: o piso do banco gerenciado já
custa US$ 50/mês. A cota do modelo também não atende à carga projetada. Em
15–20 chamadas/dia o provedor limita ou bloqueia novas chamadas; a API precisa
retornar erro ou trocar para um modelo local/pago. A estimativa de 2.000
chamadas/dia excede essa faixa em pelo menos 100 vezes.

### Cenário B — API paga

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| Modelo por API, entrada (gpt-4.1 mini) | 120 milhões de tokens | US$ 0,40/milhão (abr/2026) | US$ 48 |
| Modelo por API, saída (gpt-4.1 mini) | 30 milhões de tokens | US$ 1,60/milhão (abr/2026) | US$ 48 |
| Banco vetorial gerenciado | 1 GB-mês | US$ 0,33/GB-mês, piso de US$ 50/mês (2026) | US$ 50 |
| Objetos em MinIO local | 10 GB-mês | Software livre; hospedagem não incluída na tarifa (02/09/2026) | US$ 0 de licença |
| Tráfego de saída | 10 GB | US$ 0,09/GB (2026) | US$ 0,90 |

Custo conhecido estimado: **US$ 146,90/mês**, mais publicação da API,
hospedagem dos objetos, energia e impostos, que não estão precificados nesta
conta. O custo do modelo é US$ 96/mês para 2.000 chamadas/dia.

### Cenário C — máquina com GPU alugada

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| RTX 4090 24 GB, RunPod | 730 horas | US$ 0,34/h (ago/2026) | US$ 248,20 |
| Armazenamento anexo | 50 GB-mês | Tarifa não consta na tabela N2; cotação pendente | Não incluído |
| Tráfego de saída | 10 GB | US$ 0,09/GB (2026) | US$ 0,90 |
| Banco vetorial gerenciado, compartilhado | 1 GB-mês | Piso de US$ 50/mês (2026) | US$ 50 |
| Objetos em MinIO local, compartilhado | 10 GB-mês | Software livre; hospedagem não incluída na tarifa (02/09/2026) | US$ 0 de licença |

Custo conhecido: **US$ 299,10/mês**, mais armazenamento anexo, publicação,
hospedagem dos objetos, energia e impostos. Os US$ 50 do banco e os US$ 0,90
de tráfego são comuns ao cenário B; a comparação do ponto de equilíbrio usa
somente os custos variáveis de inferência e a hora fixa da GPU.

## 4. Unidades físicas

| Grandeza | Volume mensal |
|---|---:|
| Tokens de entrada | 120 milhões |
| Tokens de saída | 30 milhões |
| Horas de máquina com GPU | 730 horas |
| Armazenamento | 1 GB banco + 10 GB objetos + 50 GB anexo |
| Tráfego de saída | 10 GB |

## 5. Ponto de equilíbrio

**Ponto de equilíbrio: aproximadamente 5.171 requisições/dia.**

Cada requisição custa US$ 0,0016 em API: 2.000 x US$ 0,40 / 1.000.000 na
entrada, mais 500 x US$ 1,60 / 1.000.000 na saída. A máquina custa US$ 248,20
por mês; dividindo por 30 dias e pelo custo por requisição:
US$ 248,20 / 30 / US$ 0,0016 = 5.170,83 requisições/dia. Arredondei para
5.171. A referência N2 é aproximadamente 5.170/dia; a diferença é apenas o
arredondamento. Os custos fixos comuns aos dois cenários não mudam esse
cruzamento.

## 6. Recomendação

- **Recomendo:** API paga para a projeção atual de 2.000 requisições/dia.
- **Porque:** o modelo custa cerca de US$ 96/mês, abaixo dos US$ 248,20/mês da
  GPU ociosa; os custos fixos compartilhados não alteram a comparação.
- **O que mudaria a recomendação:** carga sustentada próxima ou acima de 5.171
  requisições/dia, com benchmark que confirme capacidade, latência e qualidade
  aceitáveis no modelo local.

## 7. O que não foi medido

Não medi carga real, tokens médios do AMS em produção, retentativas, chamadas
intermediárias, tarifa atual do Gemini usado no fluxo de avaliação, publicação
da API, energia, impostos, custo de hospedagem do MinIO nem preço do disco
anexo. A tarifa de gpt-4.1 mini é a referência de comparação da ficha, não a
tarifa confirmada do Gemini. O valor de US$ 146,90 do cenário B é, portanto,
um subtotal conhecido e não uma fatura total garantida.