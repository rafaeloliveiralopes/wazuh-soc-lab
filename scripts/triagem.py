"""Agrupa alertas JSONL do formato Wazuh 4.x sem imprimir dados brutos."""
import json
import sys
from collections import Counter


def resumir(linhas):
    grupos = Counter()
    for numero, linha in enumerate(linhas, 1):
        if not linha.strip():
            continue
        try:
            evento = json.loads(linha)
            regra = evento["rule"]
            nivel = regra["level"]
            agente = evento["agent"]["id"]
            codigo = regra["id"]
            if type(nivel) is not int or not 0 <= nivel <= 16:
                raise ValueError
            if not all(isinstance(x, str) and x.isascii() and x.isdigit()
                       for x in (agente, codigo)):
                raise ValueError
            grupos[nivel, agente, codigo] += 1
        except (ValueError, KeyError, TypeError):
            raise ValueError(f"Evento inválido na linha {numero}") from None
    return [{"nivel": n, "agente": a, "regra": r, "eventos": grupos[n, a, r]}
            for n, a, r in sorted(grupos, reverse=True)]


if __name__ == "__main__":
    try:
        print(json.dumps(resumir(sys.stdin), indent=2))
    except ValueError as erro:
        sys.exit(str(erro))
