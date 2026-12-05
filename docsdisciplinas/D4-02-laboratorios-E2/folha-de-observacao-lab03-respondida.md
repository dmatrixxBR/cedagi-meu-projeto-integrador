# Folha de observação — Laboratório 03 (respondida)

## Passo a passo executado

1. No perfil completo do Lab 02, publiquei a porta do PostgreSQL somente no loopback: `127.0.0.1:5432:5432`. Mantive o volume `dados-postgres` e o serviço ficou saudável.
2. Acrescentei `psycopg[binary]==3.3.9` ao `requirements.txt` e instalei a mesma versão no `.venv` do AMS, pois o SQL é enviado da máquina host.
3. Configurei `BANCO_URL` em `infra/.env` para conectar de fora do Compose por `localhost`. O executor mascarou a senha nas saídas.
4. Executei `rodar-sql.py esqueleto-lab03/01-criar-a-tabela.sql`: ativou `vector` e criou `documentos` com `id`, `caminho`, `trecho`, `criado_em` e `vetor vector(384)`.
5. Executei `rodar-sql.py vetores/carregar.sql`: carregou os 50 trechos e os 50 vetores. A conferência retornou `documentos_carregados = 50`.
6. Executei `rodar-sql.py esqueleto-lab03/02-indexar-e-buscar.sql`: criou o índice HNSW com `vector_cosine_ops` e rodou as duas buscas.
7. Executei `teste-lab03.py`; extensão, tabela, carga, índice, ordenação e filtro passaram.

## Resultados das perguntas

**1. O banco respondeu pelo endereço externo correto?**

Sim. O executor conectou a `localhost:5432`, com a porta publicada apenas em `127.0.0.1`. Dentro do Compose, a aplicação continua usando o hostname `banco`.

**2. Cinco vizinhos mais próximos de `brutos/os-003.txt`**

A queixa consultada foi: “O carro do cliente não pega de manhã, só depois que esquenta. Já trocou bateria e continua.” A busca retornou, em ordem crescente de distância:

| Posição | Trecho | Distância de cosseno |
|---|---|---:|
| 1 | `brutos/os-003.txt` | 0.000000 |
| 2 | `brutos/os-038.txt` | 0.349361 |
| 3 | `brutos/os-025.txt` | 0.381883 |
| 4 | `brutos/os-048.txt` | 0.399402 |
| 5 | `brutos/os-010.txt` | 0.399662 |

**3. Resultado com filtro por data a partir de 2026**

| Posição | Trecho | Distância de cosseno |
|---|---|---:|
| 1 | `brutos/os-038.txt` | 0.349361 |
| 2 | `brutos/os-025.txt` | 0.381883 |
| 3 | `brutos/os-048.txt` | 0.399402 |
| 4 | `brutos/os-015.txt` | 0.410146 |
| 5 | `brutos/os-021.txt` | 0.414321 |

O filtro excluiu os registros de 2025, incluindo o próprio `os-003`, e trouxe registros de 2026 para completar os cinco resultados.

**4. Dois resultados que surpreenderam e por quê**

- `brutos/os-004.txt` descreve “Dificuldade de partida a frio; motor exige várias tentativas pela manhã antes de entrar em funcionamento”, uma queixa muito próxima à do `os-003`. Mesmo assim, ficou em **41º lugar entre 50**, com distância **0.648245**, e não apareceu entre os cinco vizinhos. Isso mostra que semelhança para uma pessoa não garante proximidade no espaço vetorial.
- `brutos/os-025.txt` (amortecedores), `os-048.txt` (medidas de pneus) e `os-010.txt` (suspensão) apareceram entre os vizinhos da queixa sobre partida/bateria. A proximidade numérica, portanto, não equivale a uma recomendação mecanicamente relevante; é necessário avaliar a qualidade semântica dos vetores e do conjunto de dados.

## Evidência do teste

O teste oficial confirmou: extensão ativa, colunas corretas, 50 documentos, índice HNSW e cinco resultados crescentes; o filtro retornou cinco linhas de 2026. A saída completa está em `saida-lab03.txt`.
