#!/usr/bin/env python3
"""Genera las versiones en inglés a partir de las páginas en español.

    python3 traduccion/generar.py            genera todas
    python3 traduccion/generar.py --revisar  solo comprueba que están al día

Cada tabla .txt de esta carpeta traduce una página. Así el código de cálculo
es el mismo en los dos idiomas y solo cambian los textos. Formato:

    origen: aireviewer/index.html        rutas desde la raíz del repositorio
    destino: en/aireviewer/index.html
    - texto en español, tal como está en la página
    + texto en inglés
    ~ texto en español que debe quedarse como está

Las líneas en blanco y las que empiezan por # se ignoran. Si un texto de la
tabla ya no está en la página, el programa se para y dice cuál: hay que
actualizar la tabla. Al final avisa de lo que parezca seguir en español.
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
RASTRO = re.compile(
    r"[áéíóúñÁÉÍÓÚÑ¿¡«»]|\b(?:los|las|una|para|con|que|por|sin|más|cada|donde|entre|hasta|desde|esta|este|datos)\b|(?<=\s)del(?=\s)",
    re.I,
)


def leer(tabla):
    cab, pares, fijos, es = {}, {}, [], None
    for n, linea in enumerate(tabla.read_text(encoding="utf-8").split("\n"), 1):
        if linea.startswith("- "):
            if es is not None:
                sys.exit(f"{tabla.name}:{n}: falta la traducción de la línea anterior")
            es = linea[2:]
        elif linea.startswith("+ ") or linea == "+":
            if es is None or es in pares:
                sys.exit(f"{tabla.name}:{n}: traducción suelta o texto repetido")
            pares[es], es = linea[2:], None
        elif linea.startswith("~ "):
            fijos.append(linea[2:])
        elif re.match(r"(origen|destino): ", linea):
            clave, valor = linea.split(": ", 1)
            cab[clave] = valor.strip()
        elif linea.strip() and not linea.startswith("#"):
            sys.exit(f"{tabla.name}:{n}: no entiendo la línea")
    return cab, pares, fijos


def traducir(texto, pares, nombre):
    """Sustituye en una sola pasada, primero los textos más largos."""
    usados = set()
    patron = re.compile("|".join(re.escape(e) for e in sorted(pares, key=len, reverse=True)))

    def cambia(m):
        usados.add(m[0])
        return pares[m[0]]

    salida = patron.sub(cambia, texto)
    faltan = [e for e in pares if e not in usados]
    if faltan:
        sys.exit(f"{nombre}: estos textos ya no están en la página:\n  " + "\n  ".join(faltan))
    return salida


def visible(texto, fijos):
    """Quita comentarios, estilos y lo que se deja en español a propósito."""
    blanco = lambda m: "\n" * m[0].count("\n")
    texto = re.sub(r"<!--.*?-->|<style\b.*?</style>|/\*.*?\*/", blanco, texto, flags=re.S)
    texto = re.sub(r"(?m)(^|[\s;{}),])//(?!\s*[\w.-]+\.\w+/).*$", r"\1", texto)
    for f in fijos:
        texto = texto.replace(f, "")
    # los textos del artículo van en los dos idiomas: L('español','inglés')
    texto = re.sub(r"\bL[g]?\('(?:[^'\\]|\\.)*'", "L(''", texto)
    texto = re.sub(r"\bL[g]?\(`(?:[^`$]|\$(?!\{)|\$\{(?:[^{}`]|`[^`]*`|\{[^{}]*\})*\})*`", "L(``", texto)
    return texto


def main():
    revisar, fallo = "--revisar" in sys.argv, False
    for tabla in sorted(AQUI.glob("*.txt")):
        cab, pares, fijos = leer(tabla)
        origen, destino = RAIZ / cab["origen"], RAIZ / cab["destino"]
        salida = traducir(origen.read_text(encoding="utf-8"), pares, tabla.name)
        if revisar:
            igual = destino.exists() and destino.read_text(encoding="utf-8") == salida
            fallo |= not igual
            print(f"{cab['destino']}: {'al día' if igual else 'hay que regenerarla'}")
            continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(salida, encoding="utf-8")
        print(f"{cab['destino']}: {len(pares)} textos traducidos")
        for n, linea in enumerate(visible(salida, fijos).split("\n"), 1):
            m = RASTRO.search(linea)
            if m:
                print(f"  ¿en español? línea {n}: …{linea[max(0, m.start() - 40):m.end() + 40].strip()}…")
    sys.exit(1 if fallo else 0)


if __name__ == "__main__":
    main()
