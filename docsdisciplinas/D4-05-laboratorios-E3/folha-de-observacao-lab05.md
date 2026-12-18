# Folha de observação — Laboratório 05

**As quatro perguntas do slide 28, cada uma com o número que a sustenta.**
Respondidas por escrito, fazem parte da entrega.

**1. Qual é maior: a diferença entre p50 ou entre p95?**

p50: local **2.271,5 ms** × api gravada **1.023,0 ms**  ·  p95: local **4.311,6 ms** × api gravada **25.654,3 ms**
A diferença maior está no ( ) p50  (x) p95

&nbsp;

**2. O que aconteceu com a memória da máquina durante a execução?**

VM Podman configurada com **4 GiB**. O container do modelo usava **2,536 GB**
antes da chamada de observação e **2,543 GB** logo depois. Na origem API usei
a gravação do pacote; não houve inferência remota nem consumo de um serviço de
API medido nesta máquina.

&nbsp;

**3. A qualidade das respostas foi distinguível, no seu domínio?**

Para a mesma pergunta sobre o pedal que continua duro após a troca da
embreagem, o modelo local respondeu “reclamação” e explicou que o problema não
foi resolvido; a resposta Gemini gravada também classificou como
“reclamação” e apontou a insatisfação com o serviço. As duas concordam neste
exemplo. Vinte perguntas não bastam para concluir que uma origem tem qualidade
geralmente superior; além disso, a resposta API foi gravada em outra máquina.

&nbsp;

**4. Com que premissa de concorrência você mediu?**

(x) uma chamada por vez  ( ) várias: ______
(Esta é a seção 4 do seu PROTOCOLO.md. Um número de latência sem premissa de
concorrência não significa nada.)

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Usei o Ollama local ao vivo no Compose para as 20 medições `local`. Para o
conjunto remoto, como não havia `GEMINI_API_KEY` no ambiente, usei a origem
`api` gravada em `gravado-lab05/respostas-gravadas.json`, conforme a alternativa
do enunciado. A gravação foi medida em Windows 10, i7-12700KF, 64 GB; portanto
os tempos da segunda origem são dessa máquina, não do meu Mac. O arquivo fica
marcado como origem `gravado` para deixar essa diferença visível.
