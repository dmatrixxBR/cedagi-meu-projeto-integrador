# Pacote para fechar a entrega final

## O que está neste pacote

| Arquivo | Para quê |
|---|---|
| `N2-enunciado.pdf` | os sete itens, a tabela do que já existe, e como isso é corrigido |
| `custo-modelo.md` | o modelo da ficha de custo — preencha e entregue como `custo.md` |
| `conferir-entrega.py` | confere a **forma** dos sete itens. Não dá nota |
| `TABELA-DE-PRECOS.pdf` | os preços com a data de cada linha, e o volume ao lado de cada custo |
| o stack de referência completo | os seis serviços, para quem seguiu o caminho padrão |

**O stack de referência é bancada de provas, não entrega.** Descompacte-o em
pasta só dele — fora do seu projeto, ou numa subpasta que você põe no
`.gitignore`. Ele é um projeto completo (`Dockerfile`, `src/`, `api/`,
`infra/`), e descarregado na raiz do seu projeto cai sobre o que você escreveu
nos laboratórios. Daqui atravessam, **como modelo**, os mesmos quatro arquivos
da Atividade Orientada: `infra/docker-compose.yml`, `infra/.env.example`,
`infra/README.md` e `scripts/verifica_stack.py` — o `LEIA-ME.md` do `D4-04`
tem a tabela completa. E o `.env` dele mora em `infra/.env`: na raiz do
projeto de referência, o Compose não o lê.

## Comece pela tabela do enunciado, não pela lista

Cinco dos sete itens já existem: eles saíram dos laboratórios e da Atividade
Orientada. O que falta, de fato, são **dois serviços no arquivo de orquestração,
uma URL, a ficha de custo e um vídeo de vinte minutos de trabalho**.

Quem não faz essa conta assume o pior, e às vezes desiste de algo que estava a
duas horas de terminar.

## A ordem que economiza tempo

1. **Crie o `ENTREGA.md`** com duas linhas rotuladas — é por ele que a
   correção começa, e ele leva um minuto:

   ```
   URL: https://o-endereco-do-seu-servico/
   Vídeo: https://o-endereco-do-seu-video
   ```

   Quem publicou pela rota do túnel escreve a palavra `túnel` **na linha
   `URL:`**, com a gravação da sessão ao lado.
2. **Some os dois serviços de apoio** ao arquivo de orquestração.
3. **Preencha o `custo-modelo.md`** com a ficha do segundo sábado e a janela 2.
   Comece pelas premissas, e não pelos preços: sem elas, os números não
   significam nada.
4. **Rode o conferidor** e feche o que ele apontar.
5. **Grave o vídeo por último**, com tudo de pé — ele é a prova de que sobe.

## Sobre os preços

Use a `TABELA-DE-PRECOS`, e **anote a data da linha que você usou**. Preço sem
data envelhece em silêncio, e a ficha inteira perde o valor quando ninguém
consegue dizer de quando ela é.

**Não use preço de memória.** Se o valor que você lembra estiver certo, ele está
na tabela; se não estiver na tabela, ele não está certo.

## O que o conferidor não faz

Ele não decide se a sua recomendação é defensável, se a sua explicação demonstra
compreensão, ou se a sua arquitetura faz sentido. Isso é o professor que lê, e é
o trabalho da correção.

Ele marca com ➖ o que não julga e o que é **ausência declarada** — quem publicou
pela rota do túnel não tem URL permanente, e isso não é falha.
