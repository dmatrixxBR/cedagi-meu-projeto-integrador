"""Cria a estrutura pgvector, carrega 50 leituras AI4I e prepara o bucket."""

from __future__ import annotations

import csv
import os
from pathlib import Path

import psycopg

from ams.busca import serializar_vetor, texto_registro, vetorizar
from ams.objetos import garantir_bucket

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_AMOSTRA = RAIZ / "data" / "amostra" / "ai4i2020.csv"
QUANTIDADE = 50


def registros_amostra() -> list[dict[str, str]]:
    with CAMINHO_AMOSTRA.open(encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo))[:QUANTIDADE]


def main() -> None:
    url = os.environ.get("BANCO_URL")
    if not url:
        raise SystemExit("BANCO_URL ausente; confira infra/.env e o serviço api no Compose.")

    registros = registros_amostra()
    if len(registros) != QUANTIDADE:
        raise SystemExit(f"A amostra AI4I tem {len(registros)} registros; são necessários {QUANTIDADE}.")

    with psycopg.connect(url, autocommit=True) as conexao:
        conexao.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conexao.execute(
            """CREATE TABLE IF NOT EXISTS documentos (
                id bigserial PRIMARY KEY,
                caminho text NOT NULL UNIQUE,
                trecho text NOT NULL,
                criado_em timestamptz NOT NULL DEFAULT now(),
                vetor vector(384) NOT NULL
            )"""
        )
        conexao.execute(
            """CREATE INDEX IF NOT EXISTS documentos_vetor_hnsw_idx
               ON documentos USING hnsw (vetor vector_cosine_ops)"""
        )
        for registro in registros:
            trecho = texto_registro(registro)
            caminho = f"ai4i/udi-{int(registro['UDI']):05d}.txt"
            vetor = serializar_vetor(vetorizar(trecho))
            conexao.execute(
                """INSERT INTO documentos (caminho, trecho, vetor)
                   VALUES (%s, %s, %s::vector)
                   ON CONFLICT (caminho) DO UPDATE
                   SET trecho = EXCLUDED.trecho, vetor = EXCLUDED.vetor""",
                (caminho, trecho, vetor),
            )
        quantidade = conexao.execute(
            "SELECT count(*) FROM documentos WHERE caminho LIKE 'ai4i/%'"
        ).fetchone()[0]

    bucket = garantir_bucket()
    print(f"pgvector pronto; {quantidade} trechos industriais AI4I disponíveis.")
    print(f"armazenamento de objetos pronto; bucket: {bucket}.")


if __name__ == "__main__":
    main()
