# Recomendação de arquitetura — formato de uma página

*(material do aluno — D4-E4 slide 48; viaja também no pacote `D4-08-custo.zip`.
É a lista de conferência do slide 49 em forma de documento.)*

Uma página, nesta ordem. Se uma linha não couber na sua análise, escreva por
que não coube — linha vazia sem explicação é elemento ausente.

---

**1. A recomendação, em uma frase** *(no começo, sem preâmbulo)*

> …

**2. As premissas, numeradas, com o valor de cada uma** *(cada premissa com o
valor e a fonte; a de nº obrigatório é a taxa de utilização)*

| nº | Premissa | Valor | De onde veio |
|---|---|---|---|
| 1 | Requisições por dia (a partir de mil usuários) | | |
| 2 | Tokens por requisição (entrada e saída) | | |
| 3 | **Taxa de utilização** | | |
| 4 | … | | |

**3. A conta, com volume ao lado de cada preço** *(sem volume, a comparação é
inválida — slide 49)*

| Opção | Volume que sustenta | Custo mensal |
|---|---|---|
| … | … requisições/dia | US$ … |
| … | … requisições/dia | US$ … |

**4. O que faria esta recomendação mudar** *(o gatilho de revisão, em uma
frase: em que condição vale refazer a conta)*

> …

**5. O que não foi considerado, e por quê** *(protege quem assina; nenhuma
análise considera tudo, e a que finge considerar é a que quebra)*

> …

---

Fonte e data de cada tarifa usada: `TABELA-DE-PRECOS.md`, compilada em
02/09/2026 a partir da pesquisa P03 — e a validade dela é curta: preço de API
muda em semanas. A recomendação sem gatilho de revisão nasce vencida (slide 51).

Erros que a banca pega (slide 50) — confira antes de entregar:

- [ ] nenhum custo por token somado com custo por hora sem o volume declarado
- [ ] a calculadora do fornecedor não foi usada como conta final
- [ ] tráfego de saída e armazenamento considerados (ou declarados fora, com o porquê)
- [ ] nenhuma conclusão de "mais barato" sem a faixa em que vale
