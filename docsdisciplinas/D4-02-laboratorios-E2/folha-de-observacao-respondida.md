# Folha de observação — Laboratório 02 (respondida)

## 1. O banco responde pelo nome do serviço?

**Sim.** A aplicação usou `banco` como host na URL `postgresql://postgres:<senha>@banco:5432/projeto`. O teste de conexão de dentro do serviço `app` funcionou; não foi usado `localhost`.

## 2. Quanto tempo até aceitar conexão?

**Aproximadamente 0,76 s** nesta execução com volume novo. O container iniciou às `09:27:47.744` e o PostgreSQL registrou `database system is ready to accept connections` às `09:27:48.506`.

## 3. O dado sobreviveu ao `down` e `up` sem apagar volumes?

**Sim.** O teste oficial observou a contagem crescer de visita 1 para visita 3. Na execução manual, ela também cresceu de visita 6 para visita 8. O volume nomeado permaneceu entre as duas subidas.

## 4. O que aconteceu após `down -v`?

**O dado anterior foi apagado.** O volume foi removido; após subir o conjunto, a execução automática do serviço `app` imprimiu `resultado: visita numero 1 registrada no banco`. A execução avulsa seguinte imprimiu `resultado: visita numero 2 registrada no banco`.

## Execução

Perfil completo AMS, com `pgvector/pgvector:0.8.6-pg16`, volume nomeado `dados-postgres`, healthcheck `pg_isready` e dependência `service_healthy`. O teste oficial está em `saida-lab02.txt` na raiz do projeto.

Usei Podman/Podman Compose. O verificador chama `docker compose`; um shim temporário encaminhou esse comando para Podman. O provider não implementa a saída JSON de `ps` esperada pelo verificador, que aguardou o limite e imprimiu a lista de serviços/resultados vazia. O verificador concluiu com sucesso e a conferência direta por `podman ps`, `podman inspect` e `podman logs` confirmou o estado saudável, a conexão e as contagens acima.

O stack foi deixado ativo para o próximo laboratório. A senha local está em `infra/.env`, arquivo ignorado pelo Git.
