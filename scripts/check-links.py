"""Integridade de links da vitrine do sensor (A174).

Link interno, ancora e imagem que nao resolvem reprovam; URL externa
com 404 ou 410 definitivo apos novas tentativas reprova; fora do ar ou
bloqueio de robo vira aviso nomeado. A URL do canario A49 nunca e
acessada: reconhecida e ignorada com registro.

O abridor de rede e restrito por construcao a HTTP e HTTPS, sem
handler de arquivo: file:// e impossivel neste verificador.

Uso: python3 scripts/check-links.py [--offline] | --self-test
"""

from __future__ import annotations

import html as html_mod
import pathlib
import re
import sys
import tempfile
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
IGNORAR = {".git", "node_modules", "reports", "_site", "__pycache__"}
RE_MD = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^\s)]+)[^)]*\)")
RE_HTML = re.compile(r"""(?:href|src)\s*=\s*"([^"]+)\"""", re.IGNORECASE)
RE_URL = re.compile(r"https?://[^\s)\]<>\"'`]+")
RE_CODIGO = re.compile(r"```.*?```", re.DOTALL)


def _montar_abridor():
    abridor = urllib.request.OpenerDirector()
    abridor.add_handler(urllib.request.HTTPHandler())
    abridor.add_handler(urllib.request.HTTPSHandler())
    abridor.add_handler(urllib.request.HTTPRedirectHandler())
    abridor.add_handler(urllib.request.HTTPErrorProcessor())
    abridor.add_handler(urllib.request.HTTPDefaultErrorHandler())
    abridor.add_handler(urllib.request.UnknownHandler())
    return abridor


def extrair(texto: str) -> list[str]:
    limpo = RE_CODIGO.sub(" ", texto)
    achados = [m.group(1).strip("<>") for m in RE_MD.finditer(limpo)]
    achados += [m.group(1) for m in RE_HTML.finditer(limpo)]
    achados += [m.group(0).rstrip(".,;:") for m in RE_URL.finditer(limpo)]
    vistos: list[str] = []
    for link in achados:
        link = html_mod.unescape(link.strip())
        if link and link not in vistos:
            vistos.append(link)
    return vistos


def ancoras(caminho: pathlib.Path) -> set[str]:
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    ids = set()
    for m in re.finditer(r"^#{1,6}\s+(.+)$", texto, re.MULTILINE):
        titulo = unicodedata.normalize("NFKD", m.group(1).strip().lower())
        titulo = "".join(c for c in titulo if not unicodedata.combining(c))
        ids.add(re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", titulo)))
    ids.update(m.group(1) for m in re.finditer(r'(?:id|name)\s*=\s*"([^"]+)"', texto, re.IGNORECASE))
    return ids


def externo(url: str, timeout: float = 10) -> tuple[bool, bool, str]:
    """(ok, morto_definitivo, detalhe) com tres tentativas registradas."""
    ultimo = "sem resposta"
    for _ in range(3):
        pedido = urllib.request.Request(
            url, method="HEAD",
            headers={"User-Agent": "check-links rio-que-sobe"})
        try:
            with _montar_abridor().open(pedido, timeout=timeout) as resposta:
                if resposta.status < 400:
                    return True, False, ""
                ultimo = f"HTTP {resposta.status}"
        except urllib.error.HTTPError as erro:
            ultimo = f"HTTP {erro.code}"
            if erro.code not in (404, 410):
                return False, False, ultimo
        except (OSError, urllib.error.URLError) as erro:  # rede fora, DNS, TLS
            ultimo = type(erro).__name__
    return False, ultimo in ("HTTP 404", "HTTP 410"), ultimo


def conferir(raiz: pathlib.Path, offline: bool) -> tuple[list, list, int, int, int]:
    erros, avisos = [], []
    internos = externos = canarios = 0
    for arquivo in sorted(raiz.rglob("*")):
        if not arquivo.is_file() or arquivo.suffix not in (".md", ".html"):
            continue
        if any(parte in IGNORAR for parte in arquivo.parts):
            continue
        for link in extrair(arquivo.read_text(encoding="utf-8", errors="ignore")):
            if "canarytokens." in link:
                canarios += 1
                continue
            if re.match(r"(mailto:|tel:|data:|javascript:)", link, re.IGNORECASE):
                continue
            if re.match(r"https?://", link, re.IGNORECASE):
                externos += 1
                if offline:
                    continue
                ok, morto, detalhe = externo(link)
                if not ok and morto:
                    erros.append(f"{arquivo}: link externo morto {link} ({detalhe})")
                elif not ok:
                    avisos.append(f"{arquivo}: externo nao confirmado {link} ({detalhe})")
                continue
            caminho, _, ancora = link.partition("#")
            alvo = (arquivo.parent / urllib.parse.unquote(caminho)).resolve() \
                if caminho else arquivo
            internos += 1
            if not alvo.exists():
                erros.append(f"{arquivo}: destino interno inexistente {link}")
            elif ancora and alvo.suffix in (".md", ".html") \
                    and urllib.parse.unquote(ancora) not in ancoras(alvo):
                erros.append(f"{arquivo}: ancora inexistente {link}")
    return erros, avisos, internos, externos, canarios


def main() -> int:
    if "--self-test" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = pathlib.Path(tmp)
            (raiz / "docs").mkdir()
            (raiz / "README.md").write_text(
                "# Fixture\n[ok](docs/guia.md) [quebrado](docs/nao-existe.md) "
                "![img](falta.png) [ancora](docs/guia.md#nao-tem)\n", encoding="utf-8")
            (raiz / "docs" / "guia.md").write_text("# Guia\n## Secao real\n", encoding="utf-8")
            erros, *_ = conferir(raiz, offline=True)
            if len(erros) != 3:
                print(f"self-test REPROVADO: esperava 3 erros, veio {len(erros)}: {erros}")
                return 1
        print("self-test OK: detector reprova link interno, imagem e ancora quebrados.")
        return 0
    erros, avisos, internos, externos, canarios = conferir(
        RAIZ, offline="--offline" in sys.argv)
    for aviso in avisos:
        print("aviso:", aviso)
    if erros:
        print("links REPROVADOS:")
        for erro in erros:
            print("-", erro)
        return 1
    print(f"links OK: {internos} internos, {externos} externos conferidos, "
          f"{canarios} canario reconhecido sem acesso.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
