# Registro de execução local do modelo — D4-09

Medição realizada em 2026-12-18 com 20 chamadas sequenciais ao modelo
`qwen2.5:3b-instruct-q4_K_M`, em uma VM Podman com 4 GiB. O arquivo
`docsdisciplinas/D4-05-laboratorios-E3/medicoes-local.csv` contém as amostras;
latência inclui somente a chamada, com percentis interpolados e uma chamada por
vez.

| Medida | Resultado |
|---|---:|
| Tamanho do arquivo do modelo | aproximadamente 1,9 GB |
| Memória do container antes da chamada observada | 2,536 GB |
| Memória do container logo após a chamada | 2,543 GB |
| p50 | 2.271,5 ms |
| p95 | 4.311,6 ms |

Os 20 casos são uma amostra pequena e sequencial, não um teste de carga. A
memória foi observada com `podman stats`; não representa o consumo total da VM
nem promete o mesmo resultado em outra máquina. O modelo Ollama do Compose
final é um serviço local separado: a API publicada continua usando a linha de
base determinística e este registro não afirma que `/decidir` chamou o modelo.