# Anotações — Laboratório 05, o intervalo do meu número

Origem: ../../AO1/acertos.csv · semente 20260901 · nível 0.95 — o passo 5
do slide 20, registrado sem ninguém copiar nada à mão.

| variante | casos | taxa | intervalo 95% | largura |
|---|---:|---:|---|---:|
| variante_a | 60 | 0.5667 | [0.4333; 0.6833] | 0.2500 |
| variante_a (metade) | 30 | 0.6000 | [0.4333; 0.7667] | 0.3333 |
| variante_b | 60 | 0.6167 | [0.4833; 0.7333] | 0.2500 |
| variante_b (metade) | 30 | 0.7000 | [0.5333; 0.8667] | 0.3333 |

A largura com metade dos casos cresceu, para cada variante; a razão média foi ×1.33, perto de raiz de dois (1.4142) — e não perto do dobro: é o erro padrão encolhendo com a raiz de n (slide 15). A razão de CADA variante oscila em volta do valor previsto, porque percentil de reamostragem em dados de 0 e 1 anda em degraus.

## As quatro perguntas do slide 21

**1. Qual a largura do intervalo da sua métrica principal?**

R: A métrica principal é a taxa de acerto da decisão. Sobre os 60 casos, a Variante A tem
intervalo [0,4333; 0,6833] (largura 0,2500) e a Variante B tem [0,4833; 0,7333] (largura
0,2500) — as duas larguras são idênticas, porque reamostragem de dados binários com n e taxa
parecidos produz incerteza parecida.

**2. Os intervalos das duas variantes se sobrepõem?**

R: Sim, e muito: a faixa comum vai de 0,4833 a 0,6833 — cerca de 80% da extensão de cada
intervalo está dentro da do outro. A diferença observada entre as taxas (0,5667 contra 0,6167,
+5,00 pp) é pequena frente à largura de 0,25 de cada intervalo. Como o próprio kit avisa (e o
enunciado do Laboratório 05 também): sobreposição não decide nada sozinha — quem decide é o
intervalo da DIFERENÇA pareada, que é o Laboratório 06.

**3. Com metade dos casos, quanto a largura cresceu?**

R: De 0,2500 (60 casos) para 0,3333 (30 casos) nas duas variantes — razão ×1,33. Isso fica
abaixo do ×1,4142 (raiz de dois) previsto no slide 15 para esta amostra específica, mas é da
mesma ordem de grandeza e bem distante do ×2 que a intuição ingênua sugeriria: o erro padrão
encolhe com a raiz de n, não linearmente com n. A oscilação em torno de raiz de dois é esperada
porque, com dados 0/1, o percentil da reamostragem anda em degraus.

**4. O que essa largura permite afirmar ao seu cliente?**

R: Com 60 casos, só consigo afirmar que a taxa de acerto de cada variante está, com 95% de
confiança, em uma faixa de 25 pontos percentuais de largura (ex.: a Variante B pode estar entre
48% e 73%) — não consigo, com este tamanho de amostra, afirmar que a Variante B é melhor que a
A: os intervalos se sobrepõem fortemente e a diferença de 5 pp observada é exatamente o tamanho
que a AO1 já avisava como indistinguível de acaso nesta amostra. A frase defensável para o
cliente é: "a Variante B parece um pouco melhor, mas com 60 casos essa diferença ainda pode ser
ruído de amostragem — preciso do teste pareado (Lab 06) ou de mais casos rotulados para afirmar
melhoria com segurança."
