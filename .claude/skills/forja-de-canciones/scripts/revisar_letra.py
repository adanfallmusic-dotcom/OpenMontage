#!/usr/bin/env python3
"""Revisión mecánica de una letra en español escrita para Suno.

Uso:
    python3 revisar_letra.py letra.txt [--memoria ../references/memoria.md] [--json]
    cat letra.txt | python3 revisar_letra.py - [--memoria ...]

Qué revisa:
  * Sílabas métricas de cada verso (sinalefa + ley del acento final),
    tipo de final (aguda / llana / esdrújula) y rima asonante y consonante.
  * Palabras y frases gastadas de la lista del usuario.
  * Versos que empiezan con «Y», rellenos («otra vez», «de nuevo», «por fin»)
    y palabras repetidas tres veces (el «gancho triple» que el usuario no quiere).
  * Con --memoria: palabras de la letra que ya salieron en las huellas de
    canciones anteriores (para revisar a mano si es una repetición real).

Las etiquetas [Sección: ...] no se cuentan como versos; lo que va entre
(paréntesis) se cuenta aparte, como coros. El conteo es aproximado: sirve para
comparar el largo de los versos con el molde de la referencia, pero la última
palabra la tiene el oído.
"""

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

STRONG = set("aeoáéó")
WEAK = set("iuü")
ACC_WEAK = set("íú")
VOWELS = STRONG | WEAK | ACC_WEAK
ACCENTED = set("áéíóú")

# Lista del usuario (palabras que las IA repiten al componer). Se marcan para
# revisar: se permiten solo si la imagen es concreta y de verdad necesaria.
GASTADAS_PALABRAS = [
    "alma", "almas", "corazón", "corazones", "fuego", "llama", "llamas", "arder", "arde",
    "ardiendo", "luz", "luces", "brillar", "brilla", "brillo", "oscuridad", "sombra",
    "sombras", "tormenta", "tormentas", "calma", "cadena", "cadenas", "alas", "volar",
    "vuelo", "eco", "ecos", "susurro", "susurros", "susurrar", "tejer", "tejiste", "tapiz",
    "lienzo", "sinfonía", "danza", "danzar", "cicatriz", "cicatrices", "ceniza", "cenizas",
    "renacer", "infinito", "eternidad", "destino", "horizonte", "esperanza", "lágrima",
    "lágrimas", "viaje", "océano", "estrella", "estrellas", "faro", "ancla", "brújula",
    "refugio", "latido", "latidos", "silencio", "despertar", "magia", "universo", "anhelo",
    "ensueño", "efímero", "etéreo", "inquebrantable", "umbral", "vorágine",
]
GASTADAS_FRASES = [
    "abrazo que envuelve", "el camino de la vida", "mi verdad", "en medio de la tormenta",
    "la luz al final del túnel", "contra viento y marea", "aunque el mundo se derrumbe",
    "más allá del horizonte", "una y otra vez", "paso a paso", "de pie otra vez",
    "nunca estarás solo", "todo va a estar bien", "eres mi todo", "escribir mi historia",
    "el tiempo se detuvo", "romper el silencio", "en lo profundo de mi ser",
    "tu gracia me alcanzó", "me sacaste del lodo", "aquí estoy, señor", "rendido a tus pies",
    "llena este lugar", "que tu gloria descienda", "ríos de agua viva", "rompe cadenas",
    "rompe las cadenas",
]
RELLENOS = ["otra vez", "de nuevo", "por fin"]
RIMAS_FACILES = [
    {"corazón", "canción", "razón"}, {"amor", "dolor"}, {"vida", "herida"},
    {"cielo", "suelo", "vuelo"}, {"alma", "calma"},
]
STOPWORDS = set("""
a al algo alguien algún alguna algunas alguno algunos ante antes aquel aquella aquello
aquí así aun aún bajo bien cada casi como con contra cual cuál cuando cuándo de del desde
donde dónde dos el él ella ellas ello ellos en entre era eran eres es esa esas ese eso esos
esta está estaba estado estar estas este esto estos estoy fue fueron fui gran ha había hace
hacer hacia han has hasta hay he la las le les lo los más me mi mí mis mismo mucho muy nada
ni no nos nosotros nuestro nunca o os otra otro otros para pero poco por porque que qué
quien quién se sea ser si sí sido sin sino sobre solo sólo somos son soy su sus también
tan tanto te ti tiene todo todos tu tú tus un una uno unos usted va vamos van vas voy ya
yo y hoy cómo dije dijo dice decir quiero quieres sabe saber sé ves ver vez veces
""".split())


def sin_acentos(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def limpiar_palabra(w):
    return re.sub(r"[^a-záéíóúüñ]", "", w.lower())


def nucleos(word):
    """Núcleos silábicos de una palabra: lista de listas de índices de vocales."""
    chars = list(word)
    n = len(chars)
    es_vocal = [c in VOWELS for c in chars]
    for i, c in enumerate(chars):
        if c == "y" and (n == 1 or (i == n - 1 and i > 0)):
            es_vocal[i] = True  # «y», «hoy», «rey», «muy»
        if c == "u" and 0 < i < n - 1 and chars[i - 1] in "qg" and chars[i + 1] in "eiéí":
            es_vocal[i] = False  # u muda: que, qui, gue, gui
    spans, i = [], 0
    while i < n:
        if not es_vocal[i]:
            i += 1
            continue
        seq, j = [i], i + 1
        while j < n and (es_vocal[j] or (chars[j] == "h" and j + 1 < n and es_vocal[j + 1])):
            if es_vocal[j]:
                seq.append(j)
            j += 1
        actual = [seq[0]]
        for k in range(1, len(seq)):
            a = "i" if chars[seq[k - 1]] == "y" else chars[seq[k - 1]]
            b = "i" if chars[seq[k]] == "y" else chars[seq[k]]
            hiato = (a in STRONG and b in STRONG) or a in ACC_WEAK or b in ACC_WEAK
            if hiato:
                spans.append(actual)
                actual = [seq[k]]
            else:
                actual.append(seq[k])
        spans.append(actual)
        i = j
    return spans


def acento_desde_el_final(word, spans):
    """1 = aguda, 2 = llana, 3+ = esdrújula."""
    total = len(spans)
    if total == 0:
        return 0
    for idx, nuc in enumerate(spans):
        if any(word[k] in ACCENTED for k in nuc):
            return total - idx
    if total == 1:
        return 1
    return 2 if word[-1] in "aeiouns" else 1


def termina_en_vocal(w):
    return w == "y" or (w and w[-1] in VOWELS)


def empieza_en_vocal(w):
    if not w:
        return False
    if w == "y" or w[0] in VOWELS:
        return True
    if w[0] == "h" and len(w) > 1 and w[1] in VOWELS:
        return not (w.startswith("hie") or w.startswith("hue") or w.startswith("hui"))
    return False


def rima(word, pos, spans):
    if not spans:
        return "", ""
    idx = max(0, min(len(spans) - pos, len(spans) - 1))
    cola = sin_acentos(word[spans[idx][0]:])
    vocales = []
    for k, nuc in enumerate(spans[idx:]):
        letras = [word[i] for i in nuc]
        principal = next((c for c in letras if c in ACCENTED), None)
        if principal is None:
            principal = next((c for c in letras if c in STRONG), None)
        if principal is None:
            principal = letras[-1]
        vocales.append(sin_acentos("i" if principal == "y" else principal))
    if len(vocales) > 2:
        vocales = [vocales[0], vocales[-1]]
    return "-".join(vocales), cola


def medir_verso(texto):
    palabras = [limpiar_palabra(w) for w in re.split(r"[\s—–-]+", texto)]
    palabras = [w for w in palabras if w]
    if not palabras:
        return None
    fonologicas = sum(len(nucleos(w)) for w in palabras)
    if fonologicas == 0:  # «Mmm», «Hmm»: tarareo sin vocales
        return {"silabas": 0, "final": "-", "asonante": "", "consonante": "", "ultima": palabras[-1]}
    sinalefas = sum(1 for a, b in zip(palabras, palabras[1:]) if termina_en_vocal(a) and empieza_en_vocal(b))
    ultima = palabras[-1]
    spans = nucleos(ultima)
    pos = acento_desde_el_final(ultima, spans)
    metricas = fonologicas - sinalefas
    if pos == 1:
        metricas += 1
        tipo = "aguda"
    elif pos == 2:
        tipo = "llana"
    else:
        metricas -= 1
        tipo = "esdrújula"
    asonante, consonante = rima(ultima, pos, spans)
    return {
        "silabas": metricas,
        "final": tipo,
        "asonante": asonante,
        "consonante": consonante,
        "ultima": ultima,
    }


def separar_coros(linea):
    coros = re.findall(r"\(([^)]*)\)", linea)
    principal = re.sub(r"\([^)]*\)", " ", linea)
    principal = re.sub(r"\s+([.,;:!?…])", r"\1", principal)
    principal = re.sub(r"\s+", " ", principal).strip()
    return principal, [c.strip() for c in coros if c.strip()]


def normalizar_texto(s):
    s = s.lower()
    s = re.sub(r"[¿?¡!.,;:«»\"“”…()\[\]]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def cargar_memoria(ruta):
    """Devuelve {palabra: set(títulos)} a partir de un memoria.md con '## Título' por canción."""
    etiquetas = {"pasajes", "imágenes", "apertura", "gancho", "figuras", "frase", "título",
                 "punto", "partida", "coro", "respuesta", "cierre", "sentido", "otro", "otra"}
    indice = defaultdict(set)
    titulo = None
    with open(ruta, encoding="utf-8") as fh:
        for linea in fh:
            if linea.startswith("## "):
                titulo = linea[3:].strip()
                continue
            if linea.startswith("# "):
                titulo = None  # secciones generales: no son canciones
                continue
            if titulo is None or linea.startswith("_") or linea.startswith("<!--"):
                continue
            for w in re.findall(r"[a-záéíóúüñ]+", linea.lower()):
                if len(w) >= 4 and w not in STOPWORDS and w not in etiquetas:
                    indice[w].add(titulo)
    return indice


def revisar(texto, ruta_memoria=None):
    versos, seccion = [], "(sin sección)"
    for num, cruda in enumerate(texto.splitlines(), 1):
        linea = cruda.strip()
        if not linea:
            continue
        m = re.match(r"^\[([^\]]+)\]$", linea)
        if m:
            seccion = m.group(1).split(":")[0].strip()
            continue
        principal, coros = separar_coros(linea)
        datos = medir_verso(principal) if principal else None
        versos.append({
            "n": num, "seccion": seccion, "texto": principal, "coros": coros,
            **(datos or {"silabas": 0, "final": "-", "asonante": "", "consonante": "", "ultima": ""}),
        })

    cantado = " \n ".join(v["texto"] + " " + " ".join(v["coros"]) for v in versos)
    norm = normalizar_texto(cantado)
    norm_sin = sin_acentos(norm)
    avisos = defaultdict(list)

    for w in GASTADAS_PALABRAS:
        if re.search(r"\b" + re.escape(sin_acentos(w)) + r"\b", norm_sin):
            avisos["gastadas"].append(w)
    for f in GASTADAS_FRASES:
        if sin_acentos(normalizar_texto(f)) in norm_sin:
            avisos["gastadas"].append("«" + f + "»")
    for f in RELLENOS:
        if re.search(r"\b" + re.escape(sin_acentos(f)) + r"\b", norm_sin):
            avisos["rellenos"].append("«" + f + "»")

    for v in versos:
        if "..." in v["texto"] or "…" in v["texto"] or re.search(r"\s[—–-]\s|[—–]", v["texto"]):
            avisos["pausas_con_simbolos"].append(f"línea {v['n']}: {v['texto']}")
        if re.match(r"^[«\"¿¡(]*y\b", v["texto"].lower()):
            avisos["empiezan_con_y"].append(f"línea {v['n']}: {v['texto']}")
        palabras = [limpiar_palabra(w) for w in v["texto"].split()]
        cuenta = Counter(w for w in palabras if w and w not in STOPWORDS)
        for w, c in cuenta.items():
            if c >= 3:
                avisos["triple_en_un_verso"].append(f"línea {v['n']}: «{w}» ×{c}")

    secuencia = [w for w in (limpiar_palabra(x) for x in norm.split()) if w]
    for i in range(len(secuencia) - 2):
        if secuencia[i] == secuencia[i + 1] == secuencia[i + 2] and secuencia[i] not in STOPWORDS:
            avisos["triple_seguido"].append(f"«{secuencia[i]}» tres veces seguidas")

    finales = {v["ultima"] for v in versos if v["ultima"]}
    for grupo in RIMAS_FACILES:
        hits = sorted(grupo & finales)
        if len(hits) >= 2:
            avisos["rimas_faciles"].append(" / ".join(hits))

    if ruta_memoria:
        indice = cargar_memoria(ruta_memoria)
        propias = Counter(w for w in re.findall(r"[a-záéíóúüñ]+", norm)
                          if len(w) >= 4 and w not in STOPWORDS)
        for w in sorted(propias):
            if w in indice:
                avisos["ya_en_memoria"].append(f"«{w}»: " + ", ".join(sorted(indice[w])))

    for k in avisos:
        avisos[k] = list(dict.fromkeys(avisos[k]))
    return versos, dict(avisos)


def imprimir(versos, avisos):
    seccion = None
    for v in versos:
        if v["seccion"] != seccion:
            seccion = v["seccion"]
            print(f"\n[{seccion}]")
        coros = f"   coros: ({'; '.join(v['coros'])})" if v["coros"] else ""
        print(f"  {v['silabas']:>2} {v['final'][:1].upper()} {v['asonante']:<5} | {v['texto']}{coros}")
    print("\nLeyenda: sílabas métricas · A/L/E = final agudo, llano o esdrújulo · vocales de la rima asonante.")
    titulos = {
        "gastadas": "Palabras o frases gastadas (solo si la imagen es concreta y necesaria)",
        "rellenos": "Rellenos",
        "empiezan_con_y": "Versos que empiezan con «Y»",
        "triple_en_un_verso": "Palabra repetida 3+ veces en un verso",
        "triple_seguido": "Gancho triple",
        "pausas_con_simbolos": "Puntos suspensivos o guiones en versos cantados (en V6 aceleran la voz: usa comas y saltos de línea)",
        "rimas_faciles": "Rimas fáciles",
        "ya_en_memoria": "Palabras que ya salieron en canciones anteriores (revisa si es la misma imagen)",
    }
    if not avisos:
        print("\nSin avisos.")
    for clave, titulo in titulos.items():
        if avisos.get(clave):
            print(f"\n{titulo}:")
            for a in avisos[clave]:
                print(f"  - {a}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("letra", help="archivo .txt con la letra, o - para leer de la entrada estándar")
    ap.add_argument("--memoria", help="ruta a references/memoria.md para buscar repeticiones")
    ap.add_argument("--json", action="store_true", help="salida en JSON")
    args = ap.parse_args()
    texto = sys.stdin.read() if args.letra == "-" else open(args.letra, encoding="utf-8").read()
    versos, avisos = revisar(texto, args.memoria)
    if args.json:
        json.dump({"versos": versos, "avisos": avisos}, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        imprimir(versos, avisos)


if __name__ == "__main__":
    main()
