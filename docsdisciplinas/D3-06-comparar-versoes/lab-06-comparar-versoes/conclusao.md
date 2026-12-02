# Conclusão — meu agente melhorou? (Laboratório 06)

Conjunto: ../../AO1/acertos.csv · 60 casos pareados · semente 20260901

Os números que a frase precisa (slide 10 do D3-E4), já medidos:

- tabela (slide 8): ambos acertam 33; só variante_a 1; só variante_b 4; ambos erram 22
- pares discordantes: 5 (4 favoráveis a variante_b, 1 favoráveis a variante_a)
- teste pareado: binomial_exato (p = 0.3750) — escolhido porque 5 < 25 discordantes
- diferença observada: variante_b +5.00 pontos percentuais sobre variante_a
- intervalo da diferença, 95%: [-1.67; +11.67] pontos
- desfecho (slide 9): O INTERVALO INCLUI O ZERO — os dados são compatíveis com não haver diferença: não trocar de versão; decidir se vale ampliar o conjunto. (incluir o zero NÃO prova que as versões são iguais — com esta amostra, não se distingue.)

## A frase de conclusão defensável (slide 10)

As quatro peças: (1) a diferença observada, com a unidade; (2) o
intervalo, com o nível; (3) sobre quantos casos, e como obtidos;
(4) o que isso permite ou não permite decidir. O formato está no
slide 11. Escreva a SUA frase, com os números acima:

R: A Variante B acertou +5,00 pontos percentuais a mais que a Variante A (3 casos líquidos
a mais, 4 favoráveis a B contra 1 favorável a A, dos 5 pares discordantes); o intervalo de
95% da diferença, por reamostragem com semente 20260901, foi [-1,67; +11,67] pontos
percentuais, medido sobre os 60 casos rotulados da AO1 (30 originais do Lab 06 do D2 + 30
extraídos do AI4I2020 bruto). Como o intervalo inclui o zero — e o teste binomial exato
(escolhido porque há só 5 discordantes, abaixo do limiar de 25) deu p = 0,3750, muito acima
do limiar de 0,05 —, não posso afirmar que a Variante B é melhor: os dados são compatíveis
com não haver diferença real entre as duas regras. Recomendação a quem paga a conta: não
trocar de versão ainda com base nesta amostra; se a regra nova (sinal de
`horas_desde_manutencao`) for estrategicamente importante, o próximo passo é ampliar o
conjunto rotulado (mais que 60 casos) antes de decidir — não há base estatística, hoje,
para gastar o custo de trocar.
