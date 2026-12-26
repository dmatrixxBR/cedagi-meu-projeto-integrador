# -*- coding: utf-8 -*-
"""A chamada instrumentada do D4-E4 slide 10 — é este programa que roda ao vivo.

O que o slide mostra é a FORMA (um `with trecho(...)` envolvendo a chamada ao
modelo); aqui ela está inteira, com os dois detalhes que o recorte do slide
deixa de fora:

  1. o caminho até o pacote `exemplo` do projeto de referência (que traz o
     módulo `rastros`);
  2. a contagem de tokens vem do PRÓPRIO SERVIÇO DE MODELO, no campo `usage`
     da resposta — não é estimativa. O `cliente()` do projeto não a expõe
     porque a linha de base dele não precisa; a demonstração precisa (slide 8).

Roda igual contra os dois destinos — só o ambiente muda:

    RASTROS_DESTINO=local     python demonstrar.py     (coletor em container)
    RASTROS_DESTINO=hospedado python demonstrar.py     (camada gratuita em nuvem)

Essa forma de uma linha é do Git Bash, WSL, Linux e macOS. No Prompt de
Comando e no PowerShell as variáveis vêm em linhas PRÓPRIAS, antes da linha do
python (`set RASTROS_DESTINO=local`, ou `$env:RASTROS_DESTINO = "local"`) — e
na mesma janela, porque é esta janela que o programa vai ler.

A pasta do projeto de referência (de onde vem o módulo `rastros`) é procurada
sozinha na árvore da disciplina; fora dela, aponte-a — e é o caso da pasta do
professor:

    python demonstrar.py --referencia ..\\D4-04-comecar-a-ao1\\projeto-referencia

No destino local, RASTROS_URL=http://localhost:6006 (o coletor de pé).
No hospedado, LANGFUSE_HOST e as duas chaves vêm do ambiente — e nunca de
arquivo dentro do projeto do aluno (é o que o lab-01 confere no slide 34).
Quem conduz a aula tem as contas de teste da coordenação no arquivo
`credenciais-das-demonstracoes.env` da pasta compartilhada, que não viaja em
pacote nenhum.
O modelo é o do perfil local: MODELO_URL (padrão http://localhost:11434/v1)
e MODELO_NOME (padrão qwen2.5:3b-instruct-q4_K_M).
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def _achar_src() -> Path:
    """Pasta `src` do projeto de referência: --referencia, REFERENCIA, ou busca."""
    pedida = None
    if "--referencia" in sys.argv:
        i = sys.argv.index("--referencia")
        if i + 1 < len(sys.argv):
            pedida = sys.argv[i + 1]
    pedida = pedida or os.environ.get("REFERENCIA")
    aqui = Path(__file__).resolve().parent
    candidatas = [Path(pedida)] if pedida else [
        aqui.parents[1] / "projeto-referencia",
        aqui.parent / "D4-04-comecar-a-ao1" / "projeto-referencia",
    ]
    for c in candidatas:
        src = c / "src" if (c / "src" / "exemplo").is_dir() else c
        if (src / "exemplo").is_dir():
            return src
    sys.exit("não achei o pacote `exemplo`. Informe a pasta do projeto de referência:\n"
             "  python demonstrar.py --referencia ..\\D4-04-comecar-a-ao1\\projeto-referencia")


sys.path.insert(0, str(_achar_src()))

import httpx  # noqa: E402
from exemplo import rastros  # noqa: E402

PERGUNTA = "Quantas visitas tem na oficina hoje? Responda em uma linha."


def chamar_modelo(pergunta: str) -> tuple[str, int, int, int]:
    """Uma chamada ao modelo local; devolve (texto, latência, tokens in, tokens out).

    Os tokens são os que o SERVIÇO conta e devolve em `usage` — o mesmo campo
    que a conta de custo da disciplina de prompt vai usar.
    """
    url = os.environ.get("MODELO_URL") or "http://localhost:11434/v1"
    modelo = os.environ.get("MODELO_NOME") or "qwen2.5:3b-instruct-q4_K_M"
    inicio = time.monotonic()
    resposta = httpx.post(
        f"{url.rstrip('/')}/chat/completions",
        json={"model": modelo, "messages": [{"role": "user", "content": pergunta}],
              "stream": False},
        timeout=120.0,
    )
    resposta.raise_for_status()
    json_resp = resposta.json()
    uso = json_resp.get("usage", {})
    return (
        json_resp["choices"][0]["message"]["content"].strip(),
        int((time.monotonic() - inicio) * 1000),
        int(uso.get("prompt_tokens", 0)),
        int(uso.get("completion_tokens", 0)),
    )


def main() -> None:
    destino = os.environ.get("RASTROS_DESTINO") or "local"
    rastros.iniciar(destino=destino)

    with rastros.trecho("chamada-modelo", prompt_versao="v1") as t:
        texto, latencia_ms, tokens_entrada, tokens_saida = chamar_modelo(PERGUNTA)
        t.registrar(entrada=PERGUNTA, saida=texto,
                    tokens_entrada=tokens_entrada, tokens_saida=tokens_saida)

    rastros.fechar()
    print(f"destino dos rastros : {destino}")
    print(f"pergunta (entrada)  : {PERGUNTA}")
    print(f"resposta (saida)    : {texto}")
    print(f"tokens entrada/saída: {tokens_entrada}/{tokens_saida}")
    print(f"latência declarada  : {latencia_ms} ms")
    print("rastro enviado — abra a tela do serviço para vê-lo (slide 11, item 4)")


if __name__ == "__main__":
    main()
