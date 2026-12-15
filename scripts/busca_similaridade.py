"""Demonstra a consulta por similaridade no pgvector para o domínio AI4I."""

from __future__ import annotations

import os

import psycopg

from ams.busca import serializar_vetor, vetorizar

CONSULTA = "desgaste da ferramenta alto, torque elevado e risco de falha em maquina industrial"


def main() -> None:
    url = os.environ.get("BANCO_URL")
    if not url:
        raise SystemExit("BANCO_URL ausente; rode este script pelo serviço api do Compose.")

    vetor = serializar_vetor(vetorizar(CONSULTA))
    with psycopg.connect(url) as conexao:
        resultados = conexao.execute(
            """WITH consulta AS (SELECT %s::vector AS vetor)
               SELECT d.caminho, d.trecho, 1 - (d.vetor <=> consulta.vetor) AS similaridade
               FROM documentos AS d CROSS JOIN consulta
               WHERE starts_with(d.caminho, 'ai4i/')
               ORDER BY d.vetor <=> consulta.vetor
               LIMIT 5""",
            (vetor,),
        ).fetchall()

    if len(resultados) != 5:
        raise SystemExit(
            f"A busca encontrou {len(resultados)} resultados; rode novamente `docker compose up -d --build` "
            "na raiz do projeto para carregar os 50 trechos."
        )

    print(f"Consulta: {CONSULTA}")
    print("Cinco trechos mais similares (cosseno; maior é mais próximo):")
    for posicao, (caminho, trecho, similaridade) in enumerate(resultados, start=1):
        print(f"{posicao}. {caminho} | similaridade={similaridade:.6f}")
        print(f"   {trecho}")


if __name__ == "__main__":
    main()
