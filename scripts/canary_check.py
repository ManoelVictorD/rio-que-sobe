"""Confere o canario A49 plantado, identico e https, sem acessar a URL."""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PADRAO = re.compile(r"https://(?:[a-z0-9-]+\.)?canarytokens\.[^\s)\]<>\"']+")


def main() -> int:
    readme = PADRAO.findall((RAIZ / "README.md").read_text(encoding="utf-8"))
    ameacas = PADRAO.findall((RAIZ / "THREAT-MODEL.md").read_text(encoding="utf-8"))
    assert len(readme) == 1 and readme == ameacas, "canario https ausente ou divergente"
    print("canario https plantado e identico; URL nao acessada")
    return 0


if __name__ == "__main__":
    sys.exit(main())
