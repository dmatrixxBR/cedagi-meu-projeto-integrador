# Folha de observação — Laboratório 06

**As quatro perguntas do slide 22, cada uma com a saída ou o tempo que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou do envio até a primeira resposta?**

______ min ______ s — (do `Deploy` à primeira resposta da rota de saúde)

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

______ s — (o despertar é o número que entra na conta da tarde como custo de
latência; no roteiro 1, deixe o serviço passar os 15 minutos)

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

(Cole um trecho do registro do provedor numa falha real — a primeira
construção quebrada serve — e escreva por que o registro é o único instrumento
de diagnóstico de quem publica.)

&nbsp;

**4. A rota de saúde acusa o banco, agora que ele está longe?**

(x) acusa  ( ) não — `detalhe`: `{"api":"ok","banco":"falhou"}`.
Para mudar o estado do banco, cadastre uma `BANCO_URL` alcançável pelo Render
em Environment; o ajuste é no provedor, não no código.

&nbsp;

**A URL registrada na entrega:** https://cedagi-meu-projeto-integrador.onrender.com/health
(testada em aba anônima: (x) responde  ( ) não responde)

---

**E, se você usou uma das camadas de apoio**, ou o roteiro 2 (túnel),
registre aqui qual — sem penalidade nenhuma:

&nbsp;
