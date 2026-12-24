# Ficha de custo do meu projeto

> **Isto é um modelo. Preencha e entregue como `custo.md`.**
>
> A coluna **Volume** está em toda tabela de propósito, e o conferidor da
> entrega **recusa** linha de custo com ela em branco, e recusa também a tabela
> de preço que não tem a coluna. A razão está no slide 33: dois preços lado a
> lado, sem o volume de cada um, levam à conclusão de que a API é sempre mais
> barata — e ela é falsa a partir de um certo volume. É o volume que faz a
> comparação existir.
>
> Os preços saem da `TABELA-DE-PRECOS` do pacote, **com a data da linha que você
> usou**. Não use preço de memória, e não use preço sem data: eles mudam entre
> uma oferta e a seguinte.

---

## 1. O que este projeto faz, e quanto ele é chamado

Duas ou três linhas sobre o que o seu sistema faz, e a carga que você espera.
Se você não sabe a carga, **diga isso e escolha uma faixa** — premissa declarada
vale; número inventado sem aviso, não.

- **O que faz:**
- **Quem chama, e com que frequência:**
- **Tamanho típico de uma chamada** (entrada e saída, em tokens ou caracteres):

---

## 2. Premissas

Toda conta abaixo depende destas linhas. Quem discordar do seu resultado tem de
poder apontar **qual premissa** discorda — e é isso que torna a sua recomendação
defensável em vez de opinativa.

| Premissa | Valor que adotei | De onde veio |
|---|---|---|
| Requisições por dia | | |
| Tokens de entrada por requisição | | |
| Tokens de saída por requisição | | |
| Dias de operação por mês | | |
| Armazenamento acumulado ao fim de um ano | | |
| Tráfego de saída por mês | | |

---

## 3. Os três cenários

Preencha os três. **Cada preço com o seu volume ao lado.**

### Cenário A — camadas gratuitas

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, cota gratuita | | | |
| Banco gerenciado | | | |
| Armazenamento de objetos | | | |
| Publicação da API | | | |

**Onde este cenário para de servir:** a cota gratuita tem teto. Diga em que
volume ele estoura, e o que acontece com o seu sistema quando estourar.

### Cenário B — API paga

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, entrada | | | |
| Modelo por API, saída | | | |
| Banco gerenciado | | | |
| Armazenamento de objetos | | | |
| Tráfego de saída | | | |

**O custo aqui acompanha o uso.** Dobrar a carga dobra a conta.

### Cenário C — máquina com placa, alugada

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Hora de máquina com placa | | | |
| Armazenamento anexo | | | |
| Tráfego de saída | | | |

**O custo aqui acompanha o calendário, e não o uso.** Uma máquina alugada por
mês custa o mesmo com mil ou com cinco mil requisições por dia — e é essa
diferença de comportamento, e não o preço de hoje, que decide a arquitetura.

---

## 4. Em unidades físicas

Dinheiro é a tradução; a grandeza é esta. Ela sobrevive à mudança de tarifa, e
por isso é ela que você vai reler daqui a um ano.

| Grandeza | Volume por mês |
|---|---|
| Tokens de entrada | |
| Tokens de saída | |
| Horas de máquina | |
| GB armazenados | |
| GB trafegados | |

---

## 5. O ponto de equilíbrio

Em que volume o cenário C passa a custar menos que o B?

- **Ponto de equilíbrio que encontrei:** ______ requisições/dia
- **Como cheguei nele:**

Compare com o valor de referência da disciplina e **explique a diferença**, se
houver. Diferença não é erro: as premissas são suas, e é justamente por isso que
elas ficam declaradas na seção 2.

---

## 6. Recomendação

Uma escolha, e a razão dela. Escreva para alguém que vai decidir com base nisto.

- **Recomendo:**
- **Porque:**
- **O que mudaria a minha recomendação:**

A última linha é a que separa recomendação de palpite. Uma recomendação que
nenhum fato futuro poderia mudar não foi construída sobre fatos.

---

## 7. O que eu não medi

O que ficou de fora, e por quê. Custo de pessoa não entra aqui; custo de
serviço que você não usou também não.

**Declarar o que não foi medido vale nota.** Uma ficha que finge cobrir tudo é
menos confiável que uma que diz onde termina.
