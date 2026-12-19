# Execução do Laboratório D4-07 — publicação no Render

## O que o laboratório exige

O enunciado pede que o projeto seja publicado como serviço Docker, que `/health` responda sem sessão autenticada e que a URL pública seja registrada. A prova local do pacote valida a imagem, o bind em `0.0.0.0` e a leitura da porta externa; ela não substitui a publicação nem a verificação em aba anônima.

## Preparação feita

1. Conferi o `.gitignore` existente. Ele exclui `.env`; o arquivo não está rastreado pelo Git. Não li nem copiei seus valores para o serviço.
2. Adicionei `servidor.py` na raiz. Ele inicia `api.principal:app`, escuta em `0.0.0.0` e usa `PORT` com reserva `8000`.
3. Atualizei o `Dockerfile` para copiar `servidor.py`, incluir `scripts/`, usar saída sem buffer nos logs e executar `python servidor.py`. Mantive a cópia de `data/amostra/` que já existia no Dockerfile do projeto.
4. Executei o teste oficial `docsdisciplinas/D4-07-publicar/teste-lab06.py` com Podman. Como o Mac não tem o comando Docker, usei um adaptador temporário fora do repositório que encaminha as chamadas para Podman.

A saída está em [`saida-lab06.txt`](../../saida-lab06.txt). O teste passou: `.env` não está sendo enviado ao Git; o servidor atende os requisitos de host e porta; a imagem construiu; e `/health` respondeu HTTP 200 quando o container recebeu `PORT=8431` e `PORT=8457`.

O teste mostrou `pronto=false` nas duas execuções porque o container de teste não tem `BANCO_URL` de um banco remoto. Isso é esperado nesta prova local: a rota continua respondendo e informa o estado do banco. O critério do laboratório é a resposta externa de `/health`, não necessariamente `pronto=true`. Não reutilize no Render a URL de banco local do `.env`; para `banco: ok`, será necessário cadastrar uma conexão de banco alcançável pelo provedor.

## Publicação no Render

O serviço foi publicado a partir da branch `feature/semana-02-cpu-nuvem-ia`, com **Docker** como ambiente de build e sem importar um `.env`. A URL registrada é [`https://cedagi-meu-projeto-integrador.onrender.com/health`](https://cedagi-meu-projeto-integrador.onrender.com/health). A captura enviada mostra a rota aberta em Navegação Privada, com a resposta:

```json
{"pronto":false,"detalhe":{"api":"ok","banco":"falhou"}}
```

Isso confirma acesso público à API sem sessão autenticada. O banco falhou porque não foi configurada uma `BANCO_URL` de banco gerenciado; a resposta da rota de saúde é a esperada para essa configuração e satisfaz o critério de disponibilidade do laboratório. A URL de banco do Compose ou do `.env` local não deve ser copiada para o provedor.

A folha responde às quatro perguntas sem misturar evidências: as perguntas 1–3 usam as gravações oficiais de referência do pacote (datadas de 04/09/2026) e estão identificadas como tal; a pergunta 4 usa a resposta da sua instância, confirmada na captura e por requisição externa. Portanto, os tempos da referência não são medições do seu deploy. O tempo da sua primeira resposta e o despertar da sua instância após inatividade continuam não medidos; também não houve falha real no seu deploy para registrar.
