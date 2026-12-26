"""Gera uma chave local do n8n sem exibir nem versionar o segredo."""

from __future__ import annotations

import secrets
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_ENV = RAIZ / "infra" / ".env"
NOME_VARIAVEL = "AO1_N8N_ENCRYPTION_KEY"


def garantir_chave(caminho_env: Path = CAMINHO_ENV) -> bool:
    """Cria a chave se estiver ausente ou vazia; retorna True se a gerou."""
    if not caminho_env.is_file():
        raise FileNotFoundError(
            f"{caminho_env} não existe; copie infra/.env.example para infra/.env primeiro."
        )

    linhas = caminho_env.read_text(encoding="utf-8").splitlines()
    indices = [
        indice
        for indice, linha in enumerate(linhas)
        if linha.partition("=")[0].strip() == NOME_VARIAVEL
    ]
    if len(indices) > 1:
        raise ValueError(f"{NOME_VARIAVEL} aparece mais de uma vez em {caminho_env}.")

    if indices and linhas[indices[0]].partition("=")[2].strip():
        return False

    nova_linha = f"{NOME_VARIAVEL}={secrets.token_hex(32)}"
    if indices:
        linhas[indices[0]] = nova_linha
    else:
        linhas.append(nova_linha)

    caminho_env.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return True


def main() -> None:
    criada = garantir_chave()
    if criada:
        print("Chave local do n8n criada em infra/.env; o valor não foi exibido.")
    else:
        print("Chave local do n8n já configurada; nenhum valor foi alterado.")


if __name__ == "__main__":
    main()
