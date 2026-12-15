"""Representação determinística dos textos AI4I para a demonstração pgvector.

O hashing lexical gera vetores reproduzíveis sem baixar um modelo. Não é um
embedding semântico; serve para demonstrar carga e busca por cosseno no AO1.
"""

from __future__ import annotations

import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer

DIMENSOES_VETOR = 384
_VETORIZADOR = HashingVectorizer(
    n_features=DIMENSOES_VETOR,
    alternate_sign=False,
    ngram_range=(1, 2),
    norm="l2",
    strip_accents="unicode",
    token_pattern=r"(?u)\b[\w.]+\b",
)
_MODOS_FALHA = (
    ("TWF", "desgaste da ferramenta"),
    ("HDF", "dissipacao de calor"),
    ("PWF", "falha de potencia"),
    ("OSF", "sobrecarga"),
    ("RNF", "falha aleatoria"),
)


def texto_registro(registro: dict[str, str]) -> str:
    """Converte uma leitura real da amostra em trecho pesquisável em português."""
    modos = [descricao for coluna, descricao in _MODOS_FALHA if registro[coluna] == "1"]
    falha = "falha de maquina registrada" if registro["Machine failure"] == "1" else "sem falha registrada"
    descricao_modos = ", ".join(modos) if modos else "sem modo de falha especifico"
    return (
        f"Registro industrial UDI {registro['UDI']}, maquina {registro['Product ID']}, "
        f"tipo {registro['Type']}. Temperatura do ar {registro['Air temperature [K]']} kelvin; "
        f"temperatura do processo {registro['Process temperature [K]']} kelvin; "
        f"rotacao {registro['Rotational speed [rpm]']} rpm; torque {registro['Torque [Nm]']} Nm; "
        f"desgaste da ferramenta {registro['Tool wear [min]']} minutos. "
        f"Estado: {falha}; modos: {descricao_modos}."
    )


def vetorizar(texto: str) -> np.ndarray:
    """Gera um vetor lexical normalizado e de tamanho fixo."""
    vetor = _VETORIZADOR.transform([texto]).toarray()[0].astype(np.float32)
    if not np.any(vetor):
        raise ValueError("o texto não gerou termos para a busca vetorial.")
    return vetor


def serializar_vetor(vetor: np.ndarray) -> str:
    """Formata o vetor para conversão explícita pelo tipo vector do PostgreSQL."""
    return "[" + ",".join(f"{float(valor):.8g}" for valor in vetor) + "]"
