"""Injecao de falha de rede do verificador de links (A132).

Simula latencia, corte de conexao e timeout contra servidor local e
prova o comportamento declarado: link lento que responde passa, corte
e timeout viram aviso nomeado e nunca link morto inventado, 404
definitivo reprova como morto. O servidor local e o toxic,
deterministico e gratuito, sem servico externo.
"""

from __future__ import annotations

import http.server
import importlib.util
import pathlib
import sys
import threading
import time

RAIZ = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "check_links", RAIZ / "scripts" / "check-links.py")
_modulo = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_modulo)
externo = _modulo.externo


class Manipulador(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):  # silencio no log do teste
        pass

    def do_HEAD(self):
        if self.path == "/lento":
            time.sleep(0.25)
            self.send_response(200)
        elif self.path == "/timeout":
            time.sleep(3)
            self.send_response(200)
        elif self.path == "/corte":
            self.connection.close()
            return
        elif self.path == "/sumiu":
            self.send_response(404)
        else:
            self.send_response(200)
        self.end_headers()


def main() -> int:
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Manipulador)
    porta = servidor.server_address[1]
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{porta}"
    falhas = []
    try:
        ok, morto, detalhe = externo(f"{base}/lento", timeout=2)
        if not ok:
            falhas.append(f"latencia de 250ms deveria passar: {detalhe}")
        ok, morto, detalhe = externo(f"{base}/corte", timeout=1)
        if ok or morto:
            falhas.append(f"corte deveria virar aviso, nao morto: {detalhe}")
        ok, morto, detalhe = externo(f"{base}/timeout", timeout=0.3)
        if ok or morto:
            falhas.append(f"timeout deveria virar aviso, nao morto: {detalhe}")
        ok, morto, detalhe = externo(f"{base}/sumiu", timeout=1)
        if ok or not morto:
            falhas.append(f"404 definitivo deveria ser morto: {detalhe}")
    finally:
        servidor.shutdown()
    if falhas:
        print("falha de rede REPROVADA: " + " | ".join(falhas))
        return 1
    print("falha de rede OK: latencia passa, corte e timeout viram aviso, "
          "404 definitivo reprova.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
