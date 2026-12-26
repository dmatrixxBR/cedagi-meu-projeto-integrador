# Infraestrutura local — D4-AO1 e D4-09

Este guia registra como executar a infraestrutura e explicar cada parte. O
Compose final mantém a busca vetorial AI4I e reúne seis serviços: PostgreSQL com
pgvector, MinIO, Ollama, n8n, Phoenix e a API AMS.

## Perfil completo D4-09

O arquivo `infra/.env.example` documenta as variáveis. Em um clone novo, copie-o
sem sobrescrever configuração existente. O configurador cria uma chave local
para o n8n somente se ela estiver ausente ou vazia; ele não mostra o segredo:

```sh
cp -n infra/.env.example infra/.env
python3 scripts/configurar_chave_n8n.py
podman machine start
podman compose --env-file infra/.env -f infra/docker-compose.yml up -d --build --wait
podman compose --env-file infra/.env -f infra/docker-compose.yml ps
podman compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python scripts/verifica_stack.py
```

Não mostre o `.env` na gravação. A VM Podman deste Mac tem 4 GiB; para executar
inferência Ollama junto aos seis serviços, configure 8 GiB no Podman Desktop.
O Compose mantém a API publicada (`api.principal`) com `/health`, `/docs`,
`/decidir` e o roteador `/tools` vazio. A rota de decisão continua determinística;
Ollama é um serviço local independente e não é chamado por `/decidir`.

Para baixar e executar o modelo medido no Lab05 (a primeira transferência pode
demorar):

```sh
podman compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama pull qwen2.5:3b-instruct-q4_K_M
podman compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama list
podman compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama run qwen2.5:3b-instruct-q4_K_M "Responda apenas: modelo local ativo."
```

Os dados persistem nos volumes. Para parar sem apagá-los, use
`podman compose --env-file infra/.env -f infra/docker-compose.yml down`; não
acrescente `-v`.

## Histórico da AO1 — cinco itens avaliados

As seções abaixo preservam o registro da execução AO1 de três serviços. Para a
entrega final D4-09, use o perfil completo no início deste README; as contagens
4/4 e os comandos antigos são evidência histórica, não validação da stack atual.

| Item | Implementação | Como demonstrar |
|---|---|---|
| Compose | Seis serviços, volumes persistentes, rede interna, healthchecks e portas locais | Subir os serviços e executar `scripts/verifica_stack.py` |
| Dockerfile | Build multiestágio: dependências são instaladas no estágio de construção e copiadas para uma imagem Python enxuta | Conferir o [`Dockerfile`](../Dockerfile); o Compose raiz constrói essa imagem |
| Guia | Este passo a passo em `infra/README.md` | Explicar os comandos, os serviços e os resultados abaixo |
| Verificador | Teste item a item da API, PostgreSQL, extensão/dados pgvector e armazenamento de objetos | Executar `scripts/verifica_stack.py`; código de saída zero indica aprovação |
| Busca por similaridade | 50 trechos AI4I vetorizados e consulta que retorna os cinco mais próximos | Executar `scripts/busca_similaridade.py` e explicar a métrica |

## 1. Preparar e iniciar

Pré-requisitos: Podman Desktop iniciado (ou Docker Desktop), Compose e acesso à internet na primeira construção das imagens. Rode os comandos a partir da raiz do repositório clonado.

O arquivo de orquestração é `infra/docker-compose.yml`. Em um clone novo, crie `infra/.env` a partir do exemplo: `Copy-Item infra/.env.example infra/.env` no PowerShell ou `cp infra/.env.example infra/.env` em macOS/Linux. O arquivo `.env` é ignorado pelo Git. Os valores demonstrativos do exemplo bastam para executar localmente; as variáveis AO1 usam o prefixo `AO1_` para não colidir com as configurações gerais do projeto. Não sobrescreva um `.env` que já exista.

Os valores de exemplo servem apenas para demonstração local. Troque as credenciais antes de usar em qualquer ambiente compartilhado. Para usar um arquivo de configuração separado, passe-o com `--env-file`.

Suba o stack e construa a imagem da API; `--wait` só retorna quando os serviços com healthcheck estiverem saudáveis:

```sh
podman compose -f infra/docker-compose.yml up --wait --build
podman compose -f infra/docker-compose.yml ps
```

Com Docker, substitua `podman compose` por `docker compose`.

## 2. Entender os serviços

| Serviço | Função | Healthcheck e limite |
|---|---|---|
| `banco` | PostgreSQL 16 com pgvector; guarda textos, caminhos e vetores | `pg_isready` confirma que o PostgreSQL aceita conexões. Não confirma a extensão nem os dados; o verificador testa esses itens. Acesso: `127.0.0.1:5433` no host e `banco:5432` no Compose. |
| `objetos` | MinIO, armazenamento de objetos compatível com S3 | `/minio/health/ready` confirma prontidão do serviço. Não confirma credenciais, bucket ou leitura/escrita; o verificador faz uma gravação e leitura. Acesso interno em `objetos:9000`, sem porta publicada no host. |
| `api` | Prepara tabela e 50 trechos, depois inicia o FastAPI | Uma requisição HTTP a `/health` confirma que a API atende. Não prova que banco e armazenamento funcionam; o verificador checa as dependências. Acesso: `http://127.0.0.1:8000`. |

A porta `5433` evita conflito com o PostgreSQL do laboratório anterior, que já usa `5432`. A API conversa com os outros serviços pelos nomes `banco` e `objetos`. Volumes nomeados preservam os dados entre reinicializações.

O [`docker-compose.yml`](docker-compose.yml) define healthchecks para os três serviços. `depends_on` aguarda banco e armazenamento saudáveis antes de iniciar a API. Isso verifica prontidão básica; não substitui os testes funcionais abaixo.

## 3. Verificar cada componente

Confira a API no navegador ou no terminal:

```sh
curl -fsS http://127.0.0.1:8000/health
```

Resposta observada: `{"status":"ok","modo":"offline"}`. Essa rota confirma que a API está atendendo; isoladamente, não prova que o banco ou o S3 estejam funcionais.

Execute o verificador completo dentro do serviço da API:

```sh
podman compose -f infra/docker-compose.yml exec -T api python scripts/verifica_stack.py
```

Ele faz quatro verificações: resposta HTTP da API; conexão com PostgreSQL; extensão `vector` ativa e exatamente 50 trechos AI4I; gravação e leitura de um objeto temporário no bucket `ams`, removido ao final. Cada linha mostra `OK` ou `FALHOU` e, em caso de falha, sugere o próximo diagnóstico.

Resultado observado nesta execução: **4/4 verificações aprovadas**. O código de saída é diferente de zero se qualquer verificação falhar.

Na primeira inspeção do clone temporário, `banco` e `objetos` apareciam como `Up 25 seconds (healthy)`; `api`, como `Up 18 seconds (healthy)`. O verificador confirmou HTTP 200, conexão PostgreSQL, extensão `vector` com 50 trechos e gravação/leitura no bucket `ams`. A rota do host respondeu `{"status":"ok","modo":"offline"}`.

Também simulei uma falha sem parar o MinIO, sobrescrevendo `OBJETOS_URL` apenas no processo do verificador com `http://127.0.0.1:9`. Os três primeiros itens passaram; o quarto imprimiu `FALHOU — Armazenamento de objetos (EndpointConnectionError)`, indicou conferir URL, credenciais e healthcheck, e o processo saiu com código 1.

Antes de acertar a instalação neste Windows, o Podman informou: `WSL version 2.5.1 or later is required to run Podman. Please upgrade WSL with: wsl --update`. Depois da atualização do WSL, faltava o provedor Compose, com a mensagem `exec: "docker-compose": executable file not found in %PATH%` e `exec: "podman-compose": executable file not found in %PATH%`. A máquina foi liberada instalando Docker Compose portátil 5.8.1 pelo WinGet; não foi necessário instalar Docker Desktop.

## 4. Executar a busca top-5

```sh
podman compose -f infra/docker-compose.yml exec -T api python scripts/busca_similaridade.py
```

Na inicialização, `scripts/preparar_stack.py` lê os primeiros 50 registros de `data/amostra/ai4i2020.csv`, cria a extensão e a tabela se necessário, cria um índice HNSW e atualiza os registros de forma idempotente. O bucket S3 também é garantido nesse passo. A amostra tem 200 registros; a entrega carrega deliberadamente 50.

A consulta de demonstração pede registros com desgaste da ferramenta, torque elevado e risco de falha. A busca compara vetores usando distância cosseno no pgvector e apresenta similaridade como `1 - distância`. Resultado observado:

| Posição | Trecho | Similaridade |
|---:|---|---:|
| 1 | `ai4i/udi-01088.txt` | 0.384900 |
| 2 | `ai4i/udi-02024.txt` | 0.335196 |
| 3 | `ai4i/udi-01065.txt` | 0.325875 |
| 4 | `ai4i/udi-00692.txt` | 0.323029 |
| 5 | `ai4i/udi-01069.txt` | 0.316282 |

### O que significa “vetorial” aqui

Para manter a demonstração reproduzível e sem baixar um modelo, `src/ams/busca.py` transforma os textos em vetores de 384 dimensões com `HashingVectorizer` do scikit-learn. É uma representação lexical baseada em palavras e pares de palavras, não um embedding semântico. Portanto, os resultados demonstram armazenamento, indexação e ordenação por similaridade no pgvector, mas os escores não são probabilidades nem uma avaliação de compreensão semântica.

## 5. Encerrar sem apagar os dados

Para parar os serviços e preservar os volumes:

```sh
podman compose -f infra/docker-compose.yml down
```

Não acrescente `-v` se quiser conservar o banco e os objetos. Para iniciar novamente, use o comando `up -d --build` da etapa 1.

## Como explicar a entrega

“O Compose sobe uma API, um PostgreSQL com pgvector e um armazenamento S3 local. A API prepara 50 trechos do dataset AI4I; cada trecho recebe um vetor lexical de 384 dimensões e fica no PostgreSQL, com índice HNSW. O verificador testa cada serviço, inclusive uma gravação e leitura real no bucket. Por fim, uma consulta vetorial retorna os cinco trechos mais próximos por cosseno. O Dockerfile usa dois estágios para separar a instalação das dependências da imagem final.”

## Limites da validação

Além do checkout principal, o procedimento foi repetido em um clone local temporário, sem `.env` na raiz: o arquivo `infra/.env` foi criado a partir do exemplo, o stack subiu com `--wait`, as quatro verificações passaram e a busca retornou os cinco vizinhos. Como as mudanças ainda estão na cópia de trabalho, repita o mesmo roteiro após publicar o commit para validar o clone remoto que será entregue. O `pytest` geral não foi executado; ele não faz parte deste critério de aceite.