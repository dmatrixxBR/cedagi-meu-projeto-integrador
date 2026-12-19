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

Ainda falta conectar o repositório ao Render, criar o Web Service e confirmar a rota anônima. O repositório é público e a branch de trabalho atual é `feature/semana-02-cpu-nuvem-ia`; não envie `.env` ou chaves. No Render, selecionar este repositório e essa branch, escolher **Docker**, deixar o provedor definir `PORT` e usar `/health` para a verificação. Sem `BANCO_URL` remoto, a API deve permanecer acessível e indicar `banco: falhou` no JSON.

Não registrei uma URL, tempo de primeira publicação, despertar nem logs de falha desta conta: esses dados só podem ser observados depois de acessar o painel autenticado do Render. Não provoquei uma falha artificial para preencher a folha. Quando o serviço estiver criado, abrir `https://<servico>.onrender.com/health` em aba anônima, copiar a resposta e medir o primeiro despertar após o período de inatividade. Registrar também o trecho de log de uma falha real, se ocorrer; o pacote oferece gravações de referência identificadas como tal, não como observações desta publicação.
