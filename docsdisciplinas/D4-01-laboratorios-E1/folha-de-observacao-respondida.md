# Folha de observação — Laboratório 01 (respondida)

## 1. Tempo das duas primeiras construções

Primeira: **69,10 s** · Segunda: **10,78 s**.

A segunda construção reutilizou o cache das camadas. Como `requirements.txt` foi copiado e as dependências foram instaladas antes do código, nada precisou ser reinstalado quando o conteúdo do projeto não mudou.

## 2. Tamanho final da imagem

**1.282 MB** (1.282.193.007 bytes; `podman images` apresenta aproximadamente **1,28 GB**).

## 3. Alteração de uma linha do código

Com uma alteração temporária no valor de `temperatura_c`, a reconstrução levou **9,50 s**. O estágio de instalação das dependências e as camadas anteriores foram reutilizados do cache; o `COPY src/` e as camadas finais foram reconstruídos. O container passou a imprimir `resultado: decisão da linha de base = seguir_operando`.

## 4. Alteração do arquivo de dependências

Ao acrescentar temporariamente `rich` ao `requirements.txt`, a reconstrução levou **67,52 s**. A cópia do arquivo mudou, invalidando o cache da instalação; o `pip install` foi executado novamente no estágio de construção. Depois da medição, a linha temporária foi removida e a imagem final foi reconstruída com o `requirements.txt` original.

## Rota e observações

Usei o projeto AMS e o esqueleto do laboratório. A imagem foi construída com Podman. Como o teste do pacote chama `docker` e o cliente Docker não está instalado, usei um shim temporário `docker` → `podman` apenas durante a execução do teste.

O armazenamento operacional do Podman permanece no disco virtual da VM. 
