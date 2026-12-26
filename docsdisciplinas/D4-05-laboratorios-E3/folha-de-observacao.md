# Folha de observação — Laboratório 04

**As quatro perguntas do slide 10, cada uma com a resposta da rota colada.**
Respondidas por escrito, fazem parte da entrega.

**1. A documentação automática mostra os seus dois modelos?**

(x) sim  ( ) não — os nomes dos dois modelos que o `/docs` mostra:
`Caso` e `Decisao`

&nbsp;

**2. Derrube o banco: a rota de saúde acusa em quantos segundos?**

**0 s** — valor arredondado que o `teste-lab04.py` imprimiu no passo 4.

&nbsp;

**3. Envie uma entrada gigante. O que acontece?**

Enviei um campo `texto` com 1.000.000 caracteres. A rota respondeu HTTP 200:

```json
{"decisao":"avaliar a ordem de serviço imediatamente","fonte":"linha de base AMS por prioridade"}
```

Não considero aceitável publicar sem limite de tamanho: entradas enormes
consomem memória e processamento. Para produção, definiria um tamanho máximo
e retornaria erro 413 quando ele fosse excedido.

&nbsp;

**4. Envie um campo com o tipo errado. A mensagem ajuda?**

Enviei `"prioridade": "alta"` no lugar de um inteiro. A rota respondeu HTTP
422:

```json
{"detail":[{"type":"int_parsing","loc":["body","prioridade"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"alta"}]}
```

Sim. A mensagem identifica o campo `prioridade` e informa que o valor precisa
ser um inteiro, então a pessoa consegue corrigir a requisição sem ler o código.

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Nenhuma camada de apoio. Executei o teste oficial localmente com Podman; como
o script chama `docker` e este ambiente não tem o executável Docker, usei um
adaptador temporário fora do repositório que encaminha os comandos ao Podman.
O arquivo do teste não foi alterado.
