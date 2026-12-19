# Folha de observação — Laboratório 06

**As quatro perguntas do slide 22, cada uma com a saída ou o tempo que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou do envio até a primeira resposta?**

Na gravação oficial de referência (04/09/2026), a construção chegou a `LIVE`
em **31 s**; a primeira resposta externa de `/health` foi HTTP 200 em
**2,31 s**. Esses tempos são da referência, não do meu deploy.

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

Na gravação oficial, após 17 e 25 min o serviço ainda respondeu em cerca de
3 s. Após cerca de 11 h, a primeira chamada levou **23,753 s** e a seguinte
**2,297 s**. É a observação da referência; não medi o despertar da minha
instância.

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

Na publicação oficial de referência, o Render registrou `update_failed`; a
causa reproduzida foi `KeyError: 'OBJETOS_URL'` durante a subida, antes de
`/health` existir. O log permitiu localizar a falha no startup. Isso é da
gravação do pacote; meu deploy não teve essa falha.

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
