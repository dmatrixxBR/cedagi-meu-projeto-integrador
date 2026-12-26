# -*- coding: utf-8 -*-
"""`conferir-entrega` — os sete itens da entrega final, conferidos na forma.

    python conferir-entrega.py <a raiz do seu projeto>

**Ele não dá nota, em nenhum caminho de execução.** Ele responde uma pergunta
só: *os sete itens estão aqui, e têm a forma que o enunciado pede?* Se a sua
recomendação de custo é defensável, se a explicação demonstra compreensão e se
a arquitetura faz sentido é o professor que lê — vender isso como automático
seria vender o julgamento que É o trabalho da correção.

Três estados: ✅ passa, ❌ falha, ➖ ausência declarada ou coisa que este
programa não decide. Quem publicou pelo túnel não tem URL permanente, e isso
não é falha: é outra rota para o mesmo critério.

Código de saída: 0 se nada falhou, 1 se algo falhou, 2 se o caminho recebido
não é uma pasta. Só biblioteca padrão.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TITULO = "Conferência da entrega final"

SEIS_SERVICOS = {
    "banco": r"pgvector|postgres",
    "objetos": r"minio|s3|storage|objeto",
    "modelo": r"ollama|llama|vllm|modelo",
    "automação": r"n8n|automacao|automação",
    "observabilidade": r"langfuse|phoenix|otel|opentelemetry|rastro",
    "a sua API": r"build\s*:",
}

URL = re.compile(r"https?://[^\s)\]>]+")

# `ENTREGA.md` é lido por RÓTULO, e não por "a primeira coisa parecida com um
# endereço". Sem o rótulo, o endereço do vídeo respondia pela URL do serviço e
# fechava o item 3 de quem não tinha publicado nada.
ROTULO_URL = re.compile(r"^[-*>#\s]*url\b[^:]{0,40}:(?P<valor>.*)$", re.I | re.M)
ROTULO_VIDEO = re.compile(r"^[-*>#\s]*v[íi]deo\b[^:]{0,40}:(?P<valor>.*)$", re.I | re.M)

# Procurada só na linha da URL, e nunca no arquivo inteiro: a palavra solta em
# qualquer lugar apagava a URL permanente de quem escreveu "não precisei do
# túnel".
TUNEL = re.compile(r"t[úu]nel|trycloudflare|ngrok|localtunnel", re.I)

MODELO_ENTREGA = ("as duas linhas do `ENTREGA.md`, com os rótulos:\n"
                  "        URL: https://o-endereco-do-seu-servico/\n"
                  "        Vídeo: https://o-endereco-do-seu-video")


def _rotulo(texto: str, padrao: re.Pattern) -> str | None:
    """O valor da primeira linha rotulada, ou None se o rótulo não existe."""
    achado = padrao.search(texto)
    return achado.group("valor") if achado else None


class Item:
    def __init__(self, titulo: str, estado: str, detalhe: str = "", fazer: str = ""):
        self.titulo = titulo
        self.estado = estado
        self.detalhe = detalhe
        self.fazer = fazer

    def imprimir(self) -> None:
        marca = {"ok": "✅", "falhou": "❌", "neutro": "➖"}[self.estado]
        print(f"{marca} {self.titulo}")
        if self.detalhe:
            print(f"      {self.detalhe}")
        if self.fazer and self.estado != "ok":
            print(f"      o que fazer: {self.fazer}")


def _ler(caminho: Path) -> str:
    try:
        return caminho.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _achar(raiz: Path, *nomes: str) -> Path | None:
    for nome in nomes:
        if (raiz / nome).exists():
            return raiz / nome
    return None


def _procurar(raiz: Path, padrao: str, sufixos=(".md", ".txt", ".csv", ".json")) -> Path | None:
    """O primeiro arquivo cujo NOME casa com o padrão. Não lê conteúdo."""
    for alvo in sorted(raiz.rglob("*")):
        if ".git" in alvo.parts or not alvo.is_file():
            continue
        if alvo.suffix.lower() in sufixos and re.search(padrao, alvo.name, re.I):
            return alvo
    return None


# ── item 1 ───────────────────────────────────────────────────────────────────


def item_1_orquestracao(raiz: Path) -> list[Item]:
    arquivo = _achar(raiz, "infra/docker-compose.yml", "infra/docker-compose.yaml",
                     "docker-compose.yml", "docker-compose.yaml")
    if arquivo is None:
        return [Item("1 · O arquivo de orquestração", "falhou", "não encontrado",
                     "é o item 1, e é o artefato que sete disciplinas seguintes "
                     "assumem que existe")]
    texto = _ler(arquivo)
    faltando = [nome for nome, padrao in SEIS_SERVICOS.items()
                if not re.search(padrao, texto, re.I)]
    if faltando:
        return [Item(
            "1 · Os seis serviços", "falhou",
            "não reconhecidos: " + ", ".join(faltando),
            "os dois de apoio (automação e observabilidade) são o que a "
            "Atividade Orientada não pedia e esta entrega pede — se o serviço "
            "está lá com outro nome, o professor confere na correção",
        )]
    return [Item("1 · Os seis serviços", "ok",
                 arquivo.relative_to(raiz).as_posix())]


# ── item 2 ───────────────────────────────────────────────────────────────────


def item_2_api(raiz: Path) -> list[Item]:
    fontes = [p for p in raiz.rglob("*.py") if ".git" not in p.parts]
    junto = "\n".join(_ler(p) for p in fontes[:400])
    itens = []
    tem_saude = bool(re.search(r"[\"']/health[\"']", junto))
    itens.append(Item(
        "2 · A rota de saúde", "ok" if tem_saude else "falhou",
        "", "a rota `/health` é o que o provedor consulta para decidir se o "
        "serviço subiu, e é o que a D5 assume que existe",
    ))
    tem_tools = bool(re.search(r"tools", junto))
    itens.append(Item(
        "2 · O roteador de ferramentas, ligado e vazio",
        "ok" if tem_tools else "falhou", "",
        "ele entra vazio hoje para que a disciplina seguinte acrescente a "
        "ferramenta dela sem mexer na sua estrutura",
    ))
    testes = [p for p in raiz.rglob("test_*.py") if ".git" not in p.parts]
    testes += [p for p in raiz.rglob("*_test.py") if ".git" not in p.parts]
    itens.append(Item(
        "2 · Testes da API", "ok" if testes else "falhou",
        f"{len(testes)} arquivo(s)" if testes else "nenhum arquivo de teste",
        "o laboratório 04 já pedia os testes; aqui eles só precisam continuar "
        "passando",
    ))
    return itens


# ── item 3 ───────────────────────────────────────────────────────────────────


def item_3_url(raiz: Path) -> list[Item]:
    entrega = _achar(raiz, "ENTREGA.md", "entrega.md")
    if entrega is None:
        return [Item(
            "3 · A URL pública, registrada", "falhou", "sem `ENTREGA.md`",
            "crie `ENTREGA.md` na raiz — é por ele que a correção a distância "
            "começa. Escreva " + MODELO_ENTREGA,
        )]
    texto = _ler(entrega)
    linha = _rotulo(texto, ROTULO_URL)
    if linha is None:
        return [Item(
            "3 · A URL pública, registrada", "falhou",
            "`ENTREGA.md` sem a linha `URL:`",
            "o endereço tem de vir rotulado, senão não há como distinguir a URL "
            "do serviço da do vídeo. Escreva " + MODELO_ENTREGA,
        )]
    if TUNEL.search(linha):
        return [Item(
            "3 · A URL pública, registrada", "neutro",
            "entrega pela rota do túnel, declarada na linha `URL:`",
            "isto NÃO é falha: o túnel cumpre o critério sem conta nenhuma. "
            "Confira só que a gravação está junto — o comando, a URL que o "
            "túnel deu, e a resposta obtida sem credencial",
        )]
    achada = URL.search(linha)
    if achada:
        return [Item("3 · A URL pública, registrada", "ok", achada.group(0))]
    return [Item(
        "3 · A URL pública, registrada", "falhou",
        "a linha `URL:` está sem endereço",
        "ponha ali a URL permanente do seu serviço — ou a palavra `túnel`, se "
        "foi por essa rota que você publicou",
    )]


# ── item 4 ───────────────────────────────────────────────────────────────────


def item_4_modelo(raiz: Path) -> list[Item]:
    alvo = _procurar(raiz, r"medic|model|percentil|latenc|execucao|execução")
    if alvo is None:
        return [Item(
            "4 · O registro da execução local", "falhou", "não encontrado",
            "é a medição do laboratório 05: modelo, tamanho, memória e as "
            "latências p50 e p95",
        )]
    texto = _ler(alvo)
    tem_p50 = re.search(r"p50", texto, re.I)
    tem_p95 = re.search(r"p95", texto, re.I)
    onde = alvo.relative_to(raiz).as_posix()
    if tem_p50 and tem_p95:
        return [Item("4 · O registro da execução local", "ok", onde)]
    return [Item(
        "4 · O registro da execução local", "falhou",
        f"{onde} — sem " + ("p95" if tem_p50 else "p50 e p95"),
        "a média sozinha não descreve a espera de ninguém; é a p95 que "
        "descreve o dia ruim, e ela é item de contrato",
    )]


# ── item 5 ───────────────────────────────────────────────────────────────────


CABECALHO_PRECO = re.compile(
    r"pre[çc]o|custo|R\$|US\$|USD|BRL|d[óo]lar|/m[êe]s\b|mensal", re.I)
CABECALHO_VOLUME = re.compile(r"volume|quantidade|unidades?\b", re.I)

REGRA_DO_VOLUME = (
    "é a regra do slide 33 e do Contrato de Saída, sem exceção: dois preços "
    "lado a lado, sem o volume de cada um, levam à conclusão de que a API é "
    "sempre mais barata — e ela é falsa a partir de um certo volume. É o "
    "volume que faz a comparação existir")


def _tabelas(texto: str) -> list[tuple[int, list[str], list[tuple[int, list[str]]]]]:
    """Cada tabela do texto: a linha e as células do cabeçalho, e as linhas de
    dados. Ler TODA tabela, e não só as que declaram `Volume`, é o que torna a
    regra do slide 33 verificável: a tabela que OMITE a coluna é justamente a
    que mais precisa ser acusada, porque ela parece completa."""
    tabelas: list[tuple[int, list[str], list[tuple[int, list[str]]]]] = []
    atual = None
    for numero, linha in enumerate(texto.splitlines(), 1):
        if not linha.strip().startswith("|"):
            atual = None
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if atual is None:
            atual = (numero, celulas, [])
            tabelas.append(atual)
            continue
        if all(set(c) <= set("-: ") for c in celulas):  # a linha de separação
            continue
        atual[2].append((numero, celulas))
    return tabelas


def _volume_ao_lado(texto: str) -> Item:
    """A regra do slide 33, nos dois jeitos de quebrá-la: a célula em branco e a
    coluna que nem existe."""
    de_preco = [tb for tb in _tabelas(texto)
                if any(CABECALHO_PRECO.search(c) for c in tb[1])]
    if not de_preco:
        return Item(
            "5 · Todo preço com o volume ao lado", "neutro",
            "nenhuma tabela de preço encontrada",
            "se os seus números estão em texto corrido, este programa não "
            "consegue conferir — quem lê é o professor, e a regra vale igual: "
            + REGRA_DO_VOLUME)

    sem_coluna: list[str] = []
    vazias: list[str] = []
    for cabecalho, celulas_cab, linhas in de_preco:
        indices = [n for n, c in enumerate(celulas_cab) if CABECALHO_VOLUME.search(c)]
        if not indices:
            sem_coluna.append(str(cabecalho))
            continue
        coluna = indices[0]
        for numero, celulas in linhas:
            if coluna >= len(celulas):
                continue
            if len([c for c in celulas if c]) <= 1:
                # Linha inteiramente em branco: é o modelo ainda por preencher, e
                # acusar isso seria acusar o aluno de não ter começado.
                continue
            if not celulas[coluna]:
                vazias.append(str(numero))

    if sem_coluna:
        return Item(
            "5 · Todo preço com o volume ao lado", "falhou",
            "tabela(s) de preço sem coluna de volume, começando na(s) linha(s) "
            + ", ".join(sem_coluna[:6]),
            "acrescente a coluna `Volume` e preencha uma célula por linha: "
            + REGRA_DO_VOLUME)
    if vazias:
        return Item(
            "5 · Todo preço com o volume ao lado", "falhou",
            "linha(s) sem volume: " + ", ".join(vazias[:6]),
            REGRA_DO_VOLUME)
    return Item("5 · Todo preço com o volume ao lado", "ok")


def item_5_custo(raiz: Path) -> list[Item]:
    alvo = _achar(raiz, "custo.md", "docs/custo.md", "infra/custo.md")
    if alvo is None:
        alvo = _procurar(raiz, r"^custo", (".md",))
    if alvo is None:
        return [Item("5 · A ficha de custo", "falhou", "nenhum `custo.md`",
                     "preencha o `custo-modelo.md` do pacote e entregue como "
                     "`custo.md`")]
    texto = _ler(alvo)
    onde = alvo.relative_to(raiz).as_posix()
    itens = [Item("5 · A ficha de custo existe", "ok", onde)]

    cenarios = len(re.findall(r"^#{2,4}\s*Cen[áa]rio", texto, re.M | re.I))
    itens.append(Item(
        "5 · Os três cenários", "ok" if cenarios >= 3 else "falhou",
        f"{cenarios} encontrado(s)",
        "são três: camadas gratuitas, API paga e máquina alugada — o valor "
        "está na comparação, e duas colunas não comparam",
    ))

    itens.append(_volume_ao_lado(texto))

    tem_premissas = re.search(r"premissa", texto, re.I)
    itens.append(Item(
        "5 · As premissas, declaradas", "ok" if tem_premissas else "falhou", "",
        "sem elas ninguém pode discordar do seu resultado apontando ONDE "
        "discorda — e é isso que separa recomendação de opinião",
    ))
    tem_recomendacao = re.search(r"recomend", texto, re.I)
    itens.append(Item(
        "5 · A recomendação", "ok" if tem_recomendacao else "falhou", "",
        "a ficha termina numa escolha justificada, e não numa tabela",
    ))
    itens.append(Item(
        "5 · A recomendação é defensável?", "neutro", "",
        "este programa não julga isso, e não vai fingir que julga. Quem lê é "
        "o professor",
    ))
    return itens


# ── itens 6 e 7 ──────────────────────────────────────────────────────────────


def item_6_guia(raiz: Path) -> list[Item]:
    guia = _achar(raiz, "infra/README.md", "README.md", "infra/LEIA-ME.md")
    if guia is None:
        return [Item("6 · O guia de infraestrutura", "falhou", "",
                     "é o da Atividade Orientada, ampliado para os seis serviços")]
    texto = _ler(guia)
    return [Item(
        "6 · O guia de infraestrutura", "ok" if texto.count("```") >= 2 else "neutro",
        f"{guia.relative_to(raiz).as_posix()}, {texto.count('```') // 2} bloco(s) "
        "de comando",
        "confira se ele cobre os SEIS serviços, e não os três da atividade — e "
        "que cada comando ali foi executado por você",
    )]


def item_7_video(raiz: Path) -> list[Item]:
    entrega = _achar(raiz, "ENTREGA.md", "entrega.md")
    texto = _ler(entrega) if entrega else ""
    linha = _rotulo(texto, ROTULO_VIDEO)
    achada = URL.search(linha) if linha else None
    return [Item(
        "7 · O vídeo de três minutos", "ok" if achada else "falhou",
        achada.group(0) if achada else "",
        "registre o endereço do vídeo no `ENTREGA.md`, em linha própria e "
        "rotulada — " + MODELO_ENTREGA + ". São cerca de vinte minutos de "
        "trabalho, e gravá-lo já é subir o stack uma vez depois do fim das aulas",
    )]


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(f"{TITULO}\n\nuso: python conferir-entrega.py <a raiz do seu projeto>")
        return 2
    raiz = Path(argv[1]).expanduser().resolve()
    if not raiz.is_dir():
        print(f"❌ não é uma pasta: {raiz}")
        return 2

    print(f"{TITULO}\n{raiz}\n")
    itens: list[Item] = []
    for grupo in (item_1_orquestracao, item_2_api, item_3_url, item_4_modelo,
                  item_5_custo, item_6_guia, item_7_video):
        itens.extend(grupo(raiz))
    for item in itens:
        item.imprimir()

    falhas = [i for i in itens if i.estado == "falhou"]
    olhar = [i for i in itens if i.estado == "neutro"]
    print()
    print(f"❌ {len(falhas)} item(ns) a corrigir." if falhas
          else "✅ a forma dos sete itens está completa.")
    if olhar:
        print(f"➖ {len(olhar)} item(ns) de ausência declarada ou de leitura "
              "humana — leia cada um.")
    print("\nIsto conferiu a FORMA. Nota nenhuma sai daqui: o julgamento do que "
          "você escreveu é do professor, e é o trabalho da correção.")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
