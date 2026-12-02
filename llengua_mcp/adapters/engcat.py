"""Comprovació al web de Softcatalà quan l'índex local no troba el terme."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import quote, unquote, urlsplit

from selectolax.lexbor import LexborHTMLParser

from llengua_mcp.engcat import ATTRIBUTION, LICENSE, EngCatIndex, lookup_key
from llengua_mcp.errors import LlenguaError, now_iso
from llengua_mcp.http import HttpClient
from llengua_mcp.text import clean_text

SEARCH_URL = "https://www.softcatala.org/diccionari-angles-catala/eng/paraula/"


def parse_search(html: str, term: str, url: str) -> list[dict[str, Any]] | None:
    """Retorna entrades web, una absència verificada o None si no es pot verificar."""
    doc = LexborHTMLParser(html)
    container = doc.css_first("#results .diccionari-resultat")
    if container is None:
        return None
    if clean_text(container.text()) == "No hem trobat cap resultat de cerca.":
        # La pàgina buida no té capçalera amb el terme; el formulari conserva
        # el camí de la cerca que ha generat la pàgina.
        path = unquote(urlsplit(url).path)
        if any(
            unquote(node.attributes.get("value", "")) == path
            for node in doc.css('input[name="_wp_http_referer"]')
        ):
            return []
        return None

    heading = container.css_first("h2")
    echo = heading.css_first("strong") if heading else None
    if echo is None or lookup_key(echo.text()) != lookup_key(term):
        return None
    panels = [
        panel
        for panel in container.css(".diccionari-engcat-panel")
        if (direction := panel.css_first(".titol_llengua"))
        and clean_text(direction.text()) == "anglès → català"
    ]
    if len(panels) != 1:
        return None
    panel = panels[0]
    counter = panel.css_first(".engcat-num-results")
    count = re.fullmatch(r"\((\d+) resultats?\)", clean_text(counter.text())) if counter else None
    articles = panel.css("article.lemma")
    if not count or not articles or len(articles) != int(count[1]):
        return None

    results = []
    for article in articles:
        header = article.css_first("h2.originalword")
        if header is None:
            return None
        senses = []
        area = None
        node = article.child
        while node:
            if (
                node.tag == "span"
                and "engcat-smallcaps" in node.attributes.get("class", "").split()
            ):
                area = clean_text(node.text())
            elif node.tag == "ol":
                for sense in node.css("li"):
                    text = clean_text(sense.text(separator=" "))
                    if text:
                        senses.append({"text": text, "ambit": area})
            node = node.next
        if not senses:
            return None
        results.append(
            {
                "lema": clean_text(header.text(deep=False)),
                "encapcalament": clean_text(header.text(separator=" ")),
                "accepcions": senses,
            }
        )
    return results


class EngCatAdapter:
    def __init__(self, index: EngCatIndex, client: HttpClient) -> None:
        self.index = index
        self.client = client

    async def cerca(self, terme: str, *, limit: int = 15) -> dict[str, Any]:
        local = await self.index.cerca(terme, limit=limit)
        if local["status"] != "no_matches":
            return local

        term = local["query"]["terme"]
        url = f"{SEARCH_URL}{quote(term, safe='')}/"
        result = {
            **local,
            "source": url,
            "data_source": local["source"],
            "citation": f"{ATTRIBUTION}, {LICENSE}, cerca web: {term}",
            "retrieved_at": now_iso(),
            "local_status": "no_matches",
            "web_results": [],
        }
        warnings: list[str] = []
        try:
            response = await self.client.get_text(url, allow_not_found=True)
            warnings = response.warnings
            entries = parse_search(response.text, term, url)
        except LlenguaError:
            entries = None
        if entries is None:
            return {
                **result,
                "status": "partial",
                "web_status": "unverified",
                "total": None,
                "warnings": [*warnings, "web_search_unverified"],
                "note": "La còpia local no té coincidències; no s'ha pogut verificar la cerca web.",
            }

        selected = entries[: max(1, min(limit, 50))]
        status = "ok" if entries else "no_matches"
        return {
            **result,
            "status": status,
            "web_status": status,
            "total": len(entries),
            "returned": len(selected),
            "truncated": len(selected) < len(entries),
            "web_results": selected,
            "warnings": warnings,
        }
