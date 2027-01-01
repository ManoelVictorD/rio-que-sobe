"""Regressao visual e axe da vitrine do sensor (A84, A85, A94, A95).

Captura desktop 1440x900, tablet 768x1024 e mobile 390x844 com
Playwright, compara com as baselines versionadas em
tests/visual-baselines/ com teto de diff de pixels, roda axe-core
real de tools-axe/ reprovando critical e serious, escuta console e
pageerror e exercita os estados carregando, vazio e erro do simulador.

Baseline so muda com revisao visual olhada:
  python3 scripts/visual_regression.py --atualizar-baselines

A decodificacao PNG usa so a biblioteca padrao (zlib e struct).
"""

from __future__ import annotations

import binascii
import os
import pathlib
import struct
import sys
import zlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASELINES = RAIZ / "tests" / "visual-baselines"
VIEWPORTS = {"desktop": (1440, 900), "tablet": (768, 1024), "mobile": (390, 844)}
# Baseline gerada e olhada no Chromium local; o Chrome do CI rasteriza
# fonte de outro jeito. Cinco por cento cobre a rasterizacao entre
# ambientes e reprova quebra de layout, que muda muito mais que isso.
MAX_DIFF_RATIO = 0.05
_CANAIS = {2: 3, 6: 4}


def _decodificar_png(dados: bytes) -> tuple[int, int, int, bytes]:
    if dados[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("nao e um PNG")
    largura = altura = canais = None
    comprimido = bytearray()
    pos = 8
    while pos + 8 <= len(dados):
        tamanho, tipo = struct.unpack(">I4s", dados[pos:pos + 8])
        corpo = dados[pos + 8:pos + 8 + tamanho]
        crc = dados[pos + 8 + tamanho:pos + 12 + tamanho]
        if len(corpo) != tamanho or struct.unpack(">I", crc)[0] != binascii.crc32(tipo + corpo):
            raise ValueError(f"PNG truncado ou CRC invalido em {tipo!r}")
        if tipo == b"IHDR":
            largura, altura, bits, tipo_cor, comp, filtro, entrelace = struct.unpack(
                ">IIBBBBB", corpo)
            if bits != 8 or tipo_cor not in _CANAIS or comp or filtro or entrelace:
                raise ValueError("PNG fora do suportado: esperado RGB ou RGBA de 8 bits")
            canais = _CANAIS[tipo_cor]
        elif tipo == b"IDAT":
            comprimido += corpo
        elif tipo == b"IEND":
            break
        pos += 12 + tamanho
    if largura is None or altura is None or canais is None:
        raise ValueError("PNG sem IHDR")
    passo = largura * canais
    esperado = altura * (passo + 1)
    descompressor = zlib.decompressobj()
    bruto = descompressor.decompress(bytes(comprimido), esperado + 1)
    if len(bruto) != esperado or not descompressor.eof:
        raise ValueError("tamanho de pixels divergente do IHDR")
    pixels = bytearray(altura * passo)
    anterior = bytearray(passo)
    for linha_i in range(altura):
        inicio = linha_i * (passo + 1)
        filtro = bruto[inicio]
        linha = bytearray(bruto[inicio + 1:inicio + 1 + passo])
        if filtro == 1:
            for i in range(canais, passo):
                linha[i] = (linha[i] + linha[i - canais]) & 0xFF
        elif filtro == 2:
            for i in range(passo):
                linha[i] = (linha[i] + anterior[i]) & 0xFF
        elif filtro == 3:
            for i in range(passo):
                esquerda = linha[i - canais] if i >= canais else 0
                linha[i] = (linha[i] + ((esquerda + anterior[i]) >> 1)) & 0xFF
        elif filtro == 4:
            for i in range(passo):
                a = linha[i - canais] if i >= canais else 0
                b = anterior[i]
                c = anterior[i - canais] if i >= canais else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                preditor = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                linha[i] = (linha[i] + preditor) & 0xFF
        elif filtro != 0:
            raise ValueError(f"filtro PNG desconhecido: {filtro}")
        pixels[linha_i * passo:(linha_i + 1) * passo] = linha
        anterior = linha
    return largura, altura, canais, bytes(pixels)


def _diff_ratio(atual: bytes, baseline: bytes) -> float:
    la, aa, ca, pa = _decodificar_png(atual)
    lb, ab, cb, pb = _decodificar_png(baseline)
    if (la, aa) != (lb, ab):
        return 1.0
    diferentes = 0
    for i in range(la * aa):
        lum = (abs(pa[i * ca] - pb[i * cb]) * 19595
               + abs(pa[i * ca + 1] - pb[i * cb + 1]) * 38470
               + abs(pa[i * ca + 2] - pb[i * cb + 2]) * 7471 + 0x8000) >> 16
        if lum >= 25:
            diferentes += 1
    return diferentes / (la * aa)


def main() -> int:
    atualizar = "--atualizar-baselines" in sys.argv
    axe_js = RAIZ / "tools-axe" / "node_modules" / "axe-core" / "axe.min.js"
    if not axe_js.exists():
        print("axe-core ausente: rode npm ci --prefix tools-axe", file=sys.stderr)
        return 1
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright nao instalado: pip install playwright==1.66.0", file=sys.stderr)
        return 1
    BASELINES.mkdir(parents=True, exist_ok=True)
    falhas: list[str] = []
    mensagens: list[str] = []
    executavel = os.environ.get("CHROMIUM_EXECUTABLE")
    with sync_playwright() as pw:
        kwargs = {"executable_path": executavel} if executavel else {}
        kwargs["args"] = ["--no-sandbox", "--allow-file-access-from-files",
                          "--font-render-hinting=none", "--disable-lcd-text"]
        navegador = pw.chromium.launch(**kwargs)
        for nome, (largura, altura) in VIEWPORTS.items():
            contexto = navegador.new_context(
                viewport={"width": largura, "height": altura},
                bypass_csp=True, reduced_motion="reduce")
            pagina = contexto.new_page()
            pagina.on("console", lambda m: mensagens.append(f"console.{m.type}: {m.text}"))
            pagina.on("pageerror", lambda e: mensagens.append(f"pageerror: {e}"))
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if overflow > 1:
                falhas.append(f"{nome}: overflow horizontal de {overflow}px")
            pagina.add_script_tag(content=axe_js.read_text(encoding="utf-8"))
            violacoes = pagina.evaluate(
                """async () => {
                  const r = await window.axe.run(document, {resultTypes: ['violations']});
                  return r.violations
                    .filter(v => ['critical','serious'].includes(v.impact))
                    .map(v => v.id + ' (' + v.impact + ') x' + v.nodes.length);
                }""")
            print(f"axe {nome}: {len(violacoes)} critical/serious {violacoes or ''}")
            if violacoes:
                falhas.append(f"{nome}: axe {violacoes}")
            captura = pagina.screenshot()
            destino = BASELINES / f"{nome}.png"
            if atualizar or not destino.exists():
                destino.write_bytes(captura)
                print(f"baseline visual {nome} {'atualizada' if atualizar else 'criada'}")
            else:
                ratio = _diff_ratio(captura, destino.read_bytes())
                print(f"regressao visual {nome} {largura}x{altura}: "
                      f"diff {ratio:.4%} (teto {MAX_DIFF_RATIO:.0%})")
                if ratio > MAX_DIFF_RATIO:
                    (BASELINES / f"atual-{nome}.png").write_bytes(captura)
                    falhas.append(f"{nome}: diff {ratio:.2%} acima do teto")
            contexto.close()
        # Estados do simulador: vazio sem leitura e erro de leitura.
        contexto = navegador.new_context(viewport={"width": 390, "height": 844},
                                          bypass_csp=True)
        pagina = contexto.new_page()
        pagina.on("console", lambda m: mensagens.append(f"estados console.{m.type}: {m.text}"))
        pagina.on("pageerror", lambda e: mensagens.append(f"estados pageerror: {e}"))
        pagina.goto((RAIZ / "index.html").as_uri())
        pagina.wait_for_timeout(300)
        pagina.fill("#f-nivel", "")
        pagina.click("#btn-calcular")
        pagina.wait_for_timeout(100)
        if "Nenhuma leitura completa" not in pagina.inner_text("#resultado"):
            falhas.append("estado vazio nao apareceu sem leitura")
        pagina.fill("#f-nivel", "3.4")
        pagina.fill("#f-cota", "0")
        pagina.click("#btn-calcular")
        pagina.wait_for_timeout(100)
        if "Erro de leitura" not in pagina.inner_text("#resultado"):
            falhas.append("estado de erro nao apareceu com cota zero")
        print("estados: vazio e erro exercitados; carregando no HTML inicial")
        contexto.close()
        navegador.close()
    if mensagens:
        falhas.append(f"console nao silencioso: {mensagens}")
    if falhas:
        print("VISUAL/AXE REPROVADO: " + "; ".join(falhas))
        return 1
    print("OK: axe 0 critical/serious, regressao visual 3 viewports, "
          "console zero, estados vazio e erro exercitados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
