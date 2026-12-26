# Roteiro do vídeo — entrega final N2 (3 minutos)

## Antes de gravar

- Inicie o Podman Desktop. A VM deste Mac tem 4 GiB; para executar o modelo
  junto dos seis serviços, configure 8 GiB na VM (o host tem 16 GiB).
- Confirme que `infra/.env` existe. Não o sobrescreva. Gere e grave a chave
  local do n8n com o configurador; ele preserva chaves já existentes e não
  imprime o segredo. Nunca mostre o conteúdo do `.env` na gravação.
- Se o volume Ollama ainda estiver vazio, faça o download antes de gravar.

```sh
cd ~/projetos/cedagi-meu-projeto-integrador
python3 scripts/configurar_chave_n8n.py
podman machine start
podman compose --env-file infra/.env -f infra/docker-compose.yml up -d --build --wait
podman compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama pull qwen2.5:3b-instruct-q4_K_M
```

## Gravação, com falas e demonstrações

### 0:00–0:25 — apresentar a entrega

**Tela:** raiz do projeto e `infra/docker-compose.yml`.

**Fala:** “Esta é a entrega final da infraestrutura do AMS. O Compose reúne
PostgreSQL com pgvector, MinIO, o servidor Ollama, n8n, Phoenix e a API. Os
serviços persistentes usam volumes; portas de administração ficam limitadas ao
computador local.”

### 0:25–1:00 — subir e conferir os seis serviços

**Tela:** terminal na raiz do repositório.

```sh
python3 scripts/configurar_chave_n8n.py
podman compose --env-file infra/.env -f infra/docker-compose.yml ps
podman compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python scripts/verifica_stack.py
```

**Fala:** “O healthcheck espera os serviços ficarem prontos. O verificador
confere a API, banco, extensão e dados vetoriais, gravação no MinIO, Ollama,
n8n e Phoenix. O modelo não é baixado automaticamente na subida.”

### 1:00–1:45 — demonstrar API e roteador vazio

**Tela:** navegador em `http://127.0.0.1:8000/docs`, depois terminal.

```sh
curl -fsS http://127.0.0.1:8000/health
curl -fsS -X POST http://127.0.0.1:8000/decidir -H 'Content-Type: application/json' -d '{"texto":"inspecionar eixo da prensa","prioridade":2}'
podman compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python -c "from api.principal import roteador; print('prefixo:', roteador.prefix, '| ferramentas:', len(roteador.routes))"
```

**Fala:** “A API tem documentação automática, diagnóstico de prontidão e uma
decisão determinística pela prioridade. O prefixo `/tools` está conectado,
mas continua sem ferramentas para a disciplina seguinte. Essa rota não chama
o modelo Ollama.”

### 1:45–2:20 — demonstrar serviços de apoio

**Tela:** navegador nas interfaces locais; não abrir configurações nem
credenciais.

```sh
curl -fsS http://127.0.0.1:5678/healthz
curl -fsS http://127.0.0.1:6006/ >/dev/null && printf 'Phoenix respondeu\n'
podman compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama list
```

**Fala:** “n8n e Phoenix respondem localmente, e o Ollama mantém seus arquivos
no volume persistente. O registro de execução traz o modelo Qwen 2.5 de 3B,
20 chamadas, p50 de 2.271,5 ms e p95 de 4.311,6 ms. São medições sequenciais,
não um teste de carga.”

### 2:20–2:50 — custo e URL pública

**Tela:** `custo.md` e `ENTREGA.md`.

**Fala:** “A ficha compara três cenários com volume e data da tarifa. Para
2.000 chamadas por dia, a estimativa de API paga é US$ 96 mensais para o
modelo, contra US$ 248,20 da GPU; o cruzamento fica perto de 5.171 chamadas
por dia. A URL pública está registrada, com o estado real da última
verificação: a API responde, mas o banco publicado ainda falha.”

### 2:50–3:00 — encerrar

**Fala:** “A infraestrutura local e seus limites estão documentados. O vídeo
será publicado e seu endereço será colocado na linha `Vídeo` do `ENTREGA.md`.”

## Endereço após a gravação

Substitua `PENDENTE` em `ENTREGA.md` pela URL real do vídeo. Não invente uma
URL nem apresente o endpoint público como pronto enquanto `/health` retornar
`pronto:false`.