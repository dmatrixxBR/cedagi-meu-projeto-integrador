"""Verifica a API, PostgreSQL/pgvector e uma gravação no armazenamento S3."""

from __future__ import annotations

import os
import sys
import urllib.request
import uuid
from collections.abc import Callable

import psycopg

from ams.objetos import cliente_s3, nome_bucket


def verificar_api() -> str:
    with urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=3) as resposta:
        if resposta.status != 200:
            raise RuntimeError("a rota /health não respondeu HTTP 200")
        return "API respondeu HTTP 200 em /health"


def verificar_banco() -> str:
    url = os.environ.get("BANCO_URL")
    if not url:
        raise RuntimeError("BANCO_URL não foi definida")
    with psycopg.connect(url, connect_timeout=3) as conexao:
        conexao.execute("SELECT 1").fetchone()
    return "PostgreSQL respondeu pelo hostname de serviço banco"


def verificar_pgvector() -> str:
    url = os.environ.get("BANCO_URL")
    if not url:
        raise RuntimeError("BANCO_URL não foi definida")
    with psycopg.connect(url, connect_timeout=3) as conexao:
        extensao = conexao.execute(
            "SELECT EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'vector')"
        ).fetchone()[0]
        if not extensao:
            raise RuntimeError("extensão vector não está instalada")
        quantidade = conexao.execute(
            "SELECT count(*) FROM documentos WHERE caminho LIKE 'ai4i/%'"
        ).fetchone()[0]
        if quantidade != 50:
            raise RuntimeError(f"foram encontrados {quantidade} trechos; o esperado é 50")
    return "extensão vector ativa e 50 trechos AI4I carregados"


def verificar_objetos() -> str:
    cliente = cliente_s3()
    bucket = nome_bucket()
    chave = f"verificacao/ao1-{uuid.uuid4().hex}.txt"
    conteudo = b"verificacao AO1"
    gravado = False
    try:
        cliente.put_object(Bucket=bucket, Key=chave, Body=conteudo)
        gravado = True
        resposta = cliente.get_object(Bucket=bucket, Key=chave)
        try:
            if resposta["Body"].read() != conteudo:
                raise RuntimeError("o conteudo lido difere do que foi gravado")
        finally:
            resposta["Body"].close()
    finally:
        if gravado:
            cliente.delete_object(Bucket=bucket, Key=chave)
    return f"bucket {bucket}: gravação e leitura confirmadas no serviço objetos"


def main() -> int:
    verificacoes: list[tuple[str, Callable[[], str], str]] = [
        ("API", verificar_api, "Confira os logs com `podman compose logs api` na raiz do projeto."),
        ("PostgreSQL", verificar_banco, "Confira BANCO_URL e aguarde o healthcheck do serviço banco."),
        ("pgvector e dados", verificar_pgvector, "Confira os logs da API; ela prepara a extensão e carrega os trechos ao iniciar."),
        ("Armazenamento de objetos", verificar_objetos, "Confira OBJETOS_URL, as credenciais e o healthcheck do serviço objetos."),
    ]
    falhas = 0
    for indice, (nome, verificacao, instrucao) in enumerate(verificacoes, start=1):
        try:
            detalhe = verificacao()
        except Exception as erro:
            falhas += 1
            print(f"[{indice}/{len(verificacoes)}] FALHOU — {nome} ({type(erro).__name__}).")
            print(f"    Próximo passo: {instrucao}")
        else:
            print(f"[{indice}/{len(verificacoes)}] OK — {detalhe}.")

    if falhas:
        print(f"Stack incompleto: {falhas} verificação(ões) falharam.")
        return 1
    print("Stack verificado: todos os itens responderam.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
