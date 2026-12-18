# Protocolo de medição — Laboratório D4-05

Este protocolo adapta o protocolo de avaliação do AMS à comparação de latência entre o modelo local e a origem remota gravada. O arquivo anterior, `protocolo-avaliacao.md`, permanece preservado.

## 1. Unidade de custo — em que eu conto o consumo do modelo

- [x] tokens (entrada e saída, contados separadamente)
- [ ] requisições (cada chamada vale uma)
- [ ] horas de máquina (o que conta é o tempo de pé, não o uso)
- [ ] outra: ________________________________

## 2. Composição da latência — o que entra no número que eu chamo de latência

- [x] só a chamada ao modelo (do envio do pedido até a resposta pronta)
- [ ] a validação da entrada (montar o corpo, conferir o esquema)
- [ ] a espera na fila do serviço (tempo de resposta menos tempo de processamento)

## 3. Como calculo o p50 e o p95 sobre a amostra

- [x] interpolado: interpolação linear entre medições, como `numpy.percentile` usado na análise do projeto
- [ ] vizinho mais próximo por posto

## 4. Premissa de concorrência — com quantas chamadas simultâneas eu medi

- [x] uma chamada por vez (nada mais rodando na máquina)
- [ ] várias simultâneas: quantas? ________________