# Entrega D4-AO1: infraestrutura e busca vetorial

Este guia registra o que foi implementado, como executar a entrega e como explicar cada parte. O cenário usa o domínio de manutenção industrial AI4I já adotado pelo projeto.

## Os cinco itens avaliados

| Item | Implementação | Como demonstrar |
|---|---|---|
| Compose | PostgreSQL com pgvector, MinIO compatível com S3 e API; volumes persistentes, rede interna, dependências por healthcheck e portas locais | Subir os serviços e executar `scripts/verifica_stack.py` |
| Dockerfile | Build multiestágio: dependências são instaladas no estágio de construção e copiadas para uma imagem Python enxuta | Conferir o [`Dockerfile`](../Dockerfile); o Compose raiz constrói essa imagem |
| Guia | Este passo a passo em `infra/README.md` | Explicar os comandos, os serviços e os resultados abaixo |
| Verificador | Teste item a item da API, PostgreSQL, extensão/dados pgvector e armazenamento de objetos | Executar `scripts/verifica_stack.py`; código de saída zero indica aprovação |
| Busca por similaridade | 50 trechos AI4I vetorizados e consulta que retorna os cinco mais próximos | Executar `scripts/busca_similaridade.py` e explicar a métrica |

## 1. Preparar e iniciar

Pré-requisitos: Podman Desktop iniciado (ou Docker Desktop), Compose e acesso à internet na primeira construção das imagens. Rode os comandos a partir da raiz do repositório clonado.

O arquivo `docker-compose.yml` fica na raiz, então um clone limpo pode iniciar o ambiente sem preparação adicional. Os valores demonstrativos definidos como padrão no Compose são suficientes para uso local. Se existir um `.env` na raiz, o Compose o carrega automaticamente; as variáveis do AO1 usam o prefixo `AO1_` para não colidir com configurações gerais do projeto. Consulte [`infra/.env.example`](.env.example) para personalizar o stack; não sobrescreva um `.env` que já exista.

Os valores de exemplo servem apenas para demonstração local. Troque as credenciais antes de usar em qualquer ambiente compartilhado. Para usar um arquivo de configuração separado, passe-o com `--env-file`.

Suba o stack em segundo plano e construa a imagem da API:

```sh
podman compose up -d --build
podman compose ps
```

Com Docker, substitua `podman compose` por `docker compose`. O `--wait` foi evitado neste ambiente: a versão local do `podman-compose` continuou anexada mesmo após os healthchecks responderem. Por isso, o roteiro usa modo destacado e validações explícitas.

## 2. Entender os serviços

| Serviço | Função | Acesso neste ambiente |
|---|---|---|
| `banco` | PostgreSQL 16 com a extensão pgvector; guarda os textos, caminhos e vetores | `localhost:5433` no host; `banco:5432` dentro da rede Compose |
| `objetos` | MinIO, armazenamento de objetos compatível com S3 | `objetos:9000` apenas dentro da rede Compose; nenhuma porta do host é publicada |
| `api` | Imagem da aplicação; prepara a tabela e os 50 trechos antes de iniciar o FastAPI | `http://127.0.0.1:8000`; verificação simples em `/health` |

A porta `5433` evita conflito com o PostgreSQL do laboratório anterior, que já usa `5432`. O MinIO não publica portas no host, evitando o conflito encontrado na porta `9002`; a API conversa com ele pelo nome do serviço `objetos`. Volumes nomeados preservam os dados entre reinicializações.

O [`docker-compose.yml`](../docker-compose.yml) define healthchecks para os três serviços. `depends_on` aguarda banco e armazenamento saudáveis antes de iniciar a API. Isso verifica prontidão básica; não substitui os testes funcionais do próximo passo.

## 3. Verificar cada componente

Confira a API no navegador ou no terminal:

```sh
curl -fsS http://127.0.0.1:8000/health
```

Resposta observada: `{"status":"ok","modo":"offline"}`. Essa rota confirma que a API está atendendo; isoladamente, não prova que o banco ou o S3 estejam funcionais.

Execute o verificador completo dentro do serviço da API:

```sh
podman compose exec -T api python scripts/verifica_stack.py
```

Ele faz quatro verificações: resposta HTTP da API; conexão com PostgreSQL; extensão `vector` ativa e exatamente 50 trechos AI4I; gravação e leitura de um objeto temporário no bucket `ams`, removido ao final. Cada linha mostra `OK` ou `FALHOU` e, em caso de falha, sugere o próximo diagnóstico.

Resultado observado nesta execução: **4/4 verificações aprovadas**. O código de saída é diferente de zero se qualquer verificação falhar.

## 4. Executar a busca top-5

```sh
podman compose exec -T api python scripts/busca_similaridade.py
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
podman compose down
```

Não acrescente `-v` se quiser conservar o banco e os objetos. Para iniciar novamente, use o comando `up -d --build` da etapa 1.

## Como explicar a entrega

“O Compose sobe uma API, um PostgreSQL com pgvector e um armazenamento S3 local. A API prepara 50 trechos do dataset AI4I; cada trecho recebe um vetor lexical de 384 dimensões e fica no PostgreSQL, com índice HNSW. O verificador testa cada serviço, inclusive uma gravação e leitura real no bucket. Por fim, uma consulta vetorial retorna os cinco trechos mais próximos por cosseno. O Dockerfile usa dois estágios para separar a instalação das dependências da imagem final.”

## Limites da validação

A validação foi feita no workspace atual, com Podman, e não por clonagem limpa em outra máquina. O `pytest` não foi executado porque o interpretador Python selecionado no host não tem pytest instalado; a construção da imagem, o endpoint, as quatro verificações funcionais e a busca top-5 foram executados com sucesso dentro do stack.