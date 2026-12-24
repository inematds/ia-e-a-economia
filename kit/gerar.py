"""Gera o painel offline a partir dos indicadores versionados."""
import html
import json
from pathlib import Path
from urllib.parse import urlsplit

PASTA = Path(__file__).resolve().parent
TEMAS = ("Exposição", "Adoção", "Produtividade", "Renda")
CAMPOS = ("id", "tema", "valor", "titulo", "periodo", "tipo", "recorte", "limite", "fonte", "url")


def validar(dados):
    if not isinstance(dados, list) or not 5 <= len(dados) <= 8:
        raise ValueError("Inclua de 5 a 8 indicadores.")
    ids = set()
    for dado in dados:
        if not isinstance(dado, dict) or any(
            not isinstance(dado.get(campo), str) or not dado[campo].strip()
            for campo in CAMPOS
        ):
            raise ValueError("Preencha todos os campos de cada indicador.")
        if dado["id"] in ids or dado["tema"] not in TEMAS:
            raise ValueError(f"Identificador repetido ou tema inválido: {dado['id']}")
        url = urlsplit(dado["url"])
        if url.scheme != "https" or not url.hostname or url.username:
            raise ValueError(f"Informe uma fonte pública HTTPS: {dado['id']}")
        ids.add(dado["id"])
    if {dado["tema"] for dado in dados} != set(TEMAS):
        raise ValueError("Inclua pelo menos um indicador de cada tema.")


def montar(dados, modelo):
    validar(dados)
    cards = []
    for dado in dados:
        d = {campo: html.escape(dado[campo]) for campo in CAMPOS}
        cards.append(
            '<article class="card" data-tema="{tema}" id="{id}">'
            '<div class="tipo">{tema} · {tipo}</div><p class="valor">{valor}</p>'
            '<h2>{titulo}</h2><p class="periodo">{periodo}</p>'
            '<dl><dt>O que mede</dt><dd>{recorte}</dd>'
            '<dt>Limite da evidência</dt><dd>{limite}</dd></dl>'
            '<a href="{url}" rel="noreferrer">{fonte}</a></article>'.format(**d)
        )
    return modelo.replace("<!-- indicadores -->", "\n".join(cards), 1)


def main():
    dados = json.loads((PASTA / "dados.json").read_text(encoding="utf-8"))
    modelo = (PASTA / "modelo.html").read_text(encoding="utf-8")
    (PASTA / "index.html").write_text(montar(dados, modelo), encoding="utf-8")
    print(f"Painel gerado com {len(dados)} indicadores.")


if __name__ == "__main__":
    main()
