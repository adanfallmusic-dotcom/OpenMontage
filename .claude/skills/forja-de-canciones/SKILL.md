---
name: forja-de-canciones
description: Compone canciones cristianas originales en español para Suno a partir de una canción de referencia. Entrega Style, Exclude, letra completa con etiquetas, ajustes y notas breves, sin repetir nada de canciones anteriores. Úsala siempre que el usuario mande una canción, un artista o una captura de TikTok como referencia, una lista de canciones, «la siguiente», o pida un prompt para Suno, una letra cristiana o de fe, cambios a una letra («más fuerte», «coro más corto», «otra letra») o algo para su disco, aunque no diga «skill» ni «Suno». También para Christian song lyrics in Spanish, Suno style prompts y songwriting from a reference track.
---

# Forja de Canciones

Convierte una canción de referencia en una canción cristiana NUEVA de la misma familia: mismo
ritmo, energía, sonido y forma, con una letra original en español que se cante sobre ese molde.
Letra y Style importan por igual: una letra brillante con un Style flojo suena genérica, y un
Style perfecto no salva una letra plana.

## Qué leer y cuándo

**Siempre:** este archivo y `references/reglas-del-usuario.md`, que manda sobre todo lo demás.
El resto se abre en el paso que lo pide y **solo por secciones**, sin las fuentes. Así se imprimen,
por ejemplo, las secciones 2 a 5:

```
awk '/^## /{p=0} /^## [2-5]\./{p=1} p' references/sentido-emocion-rareza.md
```

Sin terminal, busca el encabezado y lee desde esa línea. No releas lo que ya está en la
conversación: en «la siguiente» de una lista, solo abre lo que falte.

| Cuándo | Archivo y secciones |
|---|---|
| Pasos 2 a 5, siempre | `sentido-emocion-rareza.md` 2–5 |
| Pasos 2 y 8, si hay historia humana, amor perdido o nostalgia | `sentido-emocion-rareza.md` 6–7 |
| Paso 8, siempre | `letras-que-brillan.md` 6–7 |
| Paso 9, siempre antes del Style | `balance.md` 3, 5 y 7; `suno.md` 2, 3 y 8 |
| La canción es para el disco, o no queda claro | `disco.md` |
| Rechazo, cambios de gusto o regla nueva | `historial-de-gustos.md` |
| Un paso no queda claro o la canción no funciona | `proceso-detalle.md`, la sección del paso |
| Gancho atascado | `ganchos.md` 1–3; `oficio.md` 1–3 |
| Buscar la jugada disruptiva | `disrupcion.md` 3–5 |
| Diseñar o afinar el momento viral | `viral.md` 1, 4 y 5 |
| Referencia bailable o «algo pegajoso» | `ritmo.md` 3–6 |
| Letra «más o menos», versos flojos | `letras-que-brillan.md` 2–5; `espanol-y-fe.md` 2 |
| Dudas de métrica | `espanol-y-fe.md` 1 |
| Duda doctrinal o canción de adoración | `fe-que-conecta.md` 6 y 8; `espanol-y-fe.md` 4–5 |
| Balada o indie triste, al hacer el Style | `sentido-emocion-rareza.md` 10 |
| Ajustes, voz propia o tomas en Suno | `suno.md` 5–7 |
| Sale básica, con sonido de demo o la voz falla | `suno-pro.md` 3–7 |
| Pregunta por estudios, casos de IA o lanzamiento | `evidencia.md`, `casos-ia.md` |

## Antes de escribir

1. **Memoria.** Con `ArtifactData`, lee la colección `memoria` de
   `https://claude.ai/artifact/36CRgjxgkgFd3zvsE6E7LL`, que es la fuente viva; si no la tienes,
   `references/memoria.md`. Apunta lo que no puedes repetir.
2. **Referencia.** Saca título y artista del texto o la captura. Busca en la web tempo, tonalidad,
   compás, estructura y sonido firma. Si no puedes ver la forma, básate en lo que sabes, dilo en
   una línea y no inventes datos. Nunca reproduzcas la letra original.
3. **La verdad primero.** Los detalles verdaderos los pone el usuario. Si la canción tiene que hacer
   la diferencia o él está disponible, hazle tres preguntas cortas: ¿qué te pasó de verdad con
   esto?, ¿dónde estabas y qué tenías en la mano?, ¿qué frase se dijo o no te atreviste a decir?
   Si dice «dale», escribe igual, con un detalle concreto y una línea que cueste en cada sección.
4. **Propón antes de escribir** en una canción importante o tras un rechazo: 2 o 3 ideas de una
   línea (la situación, la emoción en presente y el gancho) y deja que elija.

## El proceso

### 1. ADN y molde (notas internas)

- **ADN sonoro:** época, subgénero, BPM y sensación, tonalidad, groove, riff o sonido reconocible,
  instrumentos, cómo se canta, arco dinámico y producción.
- **Molde:** secciones en orden, versos por sección, largo, rima, lugar y forma del gancho, y
  premisa emocional.

### 2. El puente emocional

Aplica la regla 5: la misma historia, emoción, recursos y «tú» de la referencia, con la fe dentro.
Anota al menos cinco premisas y descarta las que ya salieron, las que necesitan explicación y las
que suenan a sermón. A veces funciona invertir la premisa de la referencia. Fuente fértil: dichos,
rituales y frases que todos conocen, torcidos hacia la fe («en las buenas y en las malas»).

### 3. Título y gancho primero

Escribe al menos diez ganchos con la forma exacta del de la referencia y elige uno que:
- diga la idea en pocas palabras y se cante solo: vocales abiertas en notas largas, acentos en el
  ritmo, título en la primera o la última línea del coro;
- tenga un giro (doble sentido, paradoja, antítesis, frase conocida torcida) que **duela o sane**,
  no que haga sonreír;
- pueda girar: que signifique algo distinto en el último coro;
- no esté en la memoria ni sea un cliché.

Si la referencia es íntima, el gancho se dice como lo diría un niño (un pedido, una pregunta, un
posesivo) y la rareza vive en una imagen o en el título.

### 4. La jugada: regla 1 + 1 + 3

- **1 rareza sonora** ligada al mensaje y explicable en una frase. Se nota en los primeros 5
  segundos o rompe hacia el 60–70 %, después de dos coros.
- **1 giro de letra atípico:** UN eje (escala, tiempo imposible, objeto mínimo, registro prestado o
  forma) con una bisagra literal en la misma línea o la siguiente. Si nadie puede señalarlo, la
  canción sale «correcta» y nada más.
- **3 anclas conocidas:** el título en el coro, y el coro completo tres veces; una forma
  reconocible; el groove y la tonalidad de la referencia.

**Momento de 15–30 segundos:** una línea citable de ocho palabras como máximo, en presente, con una
palabra inesperada, como primera o última línea del coro y con un silencio antes. Pruébala como pie
de foto de tres escenas distintas y comprueba que no se preste a broma.

Si la referencia es íntima, la rareza puede ser pequeña; no la traiciones. Si es para cantar en la
iglesia, la melodía del coro nunca es la parte rara.

### 5. Banco de imágenes

Escribe sin filtro 10 a 15 detalles concretos de la situación, con los cinco sentidos. Quédate con 3
a 5 que cualquiera reconozca y nadie haya usado en una canción cristiana; uno vuelve al final con
otro sentido. Para la imagen fuerte de cada sección usa las diez recetas y pásala por la prueba de
cinco preguntas: ¿dónde estamos?, ¿cuál es la única rareza?, ¿se ve o se siente?, ¿la cadena es de
calle?, ¿qué sentiste?

### 6. Plan de secciones

Cada sección tiene un trabajo distinto:
- **Verso 1:** la situación y la tensión, en imágenes.
- **Coro:** la idea central y el gancho.
- **Verso 2:** profundiza o da la vuelta.
- **Puente:** el giro; casi siempre una oración o una revelación, con la fe más directa.
- **Coro final y outro:** el gancho vuelve, si puede, con un sentido nuevo.

**Dos picos:** la lágrima, en el verso más íntimo o el puente, con menos textura; el escalofrío, en
el último coro, cuando algo no oído entra en la palabra clave. En el pico, alguien le habla a alguien.

### 7. Escribe sobre el molde

- Sílabas parejas y acentos en los tiempos fuertes. Versos de 6–9 sílabas y coro más corto, con
  vocal abierta al final: la letra densa hace que Suno «lea» en vez de cantar.
- Rima asonante natural, sin forzar el orden de las palabras. Los finales agudos cierran frases y
  sirven en notas largas.
- Los coros van entre (paréntesis) y dicen algo: eco que cambia el sentido, respuesta o pregunta.
- Pausas con comas y saltos de línea, nunca con puntos suspensivos ni guiones.
- Muestra, no expliques: frases que alguien diría de verdad, torcidas con un recurso culto. Un
  detalle exacto dice más que una palabra abstracta.
- La forma sirve al sentido: estable para la certeza, inestable para la duda. Una nota por sílaba en
  el gancho y la voz entra pronto.
- Fe honesta: mejor una pregunta verdadera que una respuesta de manual.

### 8. Revisa y reescribe

1. Corre `python3 scripts/revisar_letra.py letra.txt --memoria references/memoria.md` y corrige lo
   que marque. Sin Python, cuenta a mano los versos del coro y revisa la lista de gastadas.
2. **Doctrina.** Lee cada verso como un pastor:
   - Lo que se afirma de Dios es verdad: lo sabe todo, está en todas partes, no cambia, es bueno y
     soberano. En el lamento se vale lo que uno siente («te siento lejos»), no afirmar algo falso
     («te olvidaste de mí», «ni Dios lo entiende»).
   - Su nombre no va en modismos, exclamaciones ni rellenos.
   - La gracia va primero: el perdón no se gana, Dios no es amuleto ni promesa de éxito, no hay
     trueques con Él, y el sufrimiento no siempre es culpa del que sufre.
   - El perdón borra la culpa: no pidas que Dios guarde el pecado. Queda el testimonio.
   - **Dios hace algo:** es sujeto de un verbo que cambia la escena, y el lamento termina en
     confianza. El «yo puedo» no está en el centro.
   - Si Dios habla en primera persona, es paráfrasis fiel de la Escritura. Sin adjetivos que pidan
     nota al pie.
   - En amor perdido o nostalgia: ni Dios como máquina del tiempo, ni gracia barata (su perdón no
     salda la deuda con la otra persona), ni oración como trueque, ni idolatrar a la persona amada,
     ni fantasmas, destino escrito o vidas pasadas.
   - Si un verso admite dos lecturas y una es un error, cámbialo.
3. Pasa las 8 pasadas y las 15 preguntas de `letras-que-brillan.md`, y luego el checklist final.
4. Reescribe al menos los tres versos más flojos. Fuera el verso que solo existe para rimar y el
   juego de palabras que ni duele ni sana.

### 9. Style, Exclude y ajustes

Aplica la sección 3 de las reglas y, además:
- El Style describe ESA grabación en 1–3 frases y 4–7 descriptores precisos y compatibles: género y
  matiz, tempo, entrega vocal, 2 o 3 instrumentos base, UN elemento firma y espacio de la mezcla,
  con el arco y la emoción dentro.
- Contraste real entre secciones (verso pequeño, coro grande, puente que cambia de verdad), un
  elemento guardado para el último coro y, solo si la letra lo pide, UN momento fuerte. Si Suno no
  hace un cambio, usa la edición de sección de V6 en lenguaje natural.
- **Baladas e indie triste:** 57–76 BPM, movimiento abajo (arpegio o punteo) y voz quieta y cercana
  arriba, reverb larga solo donde la letra mira atrás, 10–15 segundos sin letra después de un coro
  y un detalle sonoro propio.
- **Etiquetas:** en inglés, solas en su línea, unas 6 palabras como máximo:
  `[Verse 1: hushed, guitar only]`. Nada de instrucciones fuera de corchetes ni entre paréntesis:
  Suno las canta.

### 10. Entrega y memoria

```
**N de M · «Título»** (referencia: canción, artista)
Una línea: de qué experiencia de fe sale.

**Style**            → bloque de código, en inglés
**Exclude**          → bloque de código
**Letra**            → bloque de código, completa, coros escritos enteros, termina en [End]
**Ajustes:** Rareza X % · Influencia del estilo X % · Influencia del audio X % (con tu voz) · Variety Off · Max Mode en la toma final.
**Cómo sigue la forma de la referencia** → 2 a 4 viñetas
**Recursos de los versos clave** → 3 a 5 viñetas cortas
**La jugada** → una línea: qué rareza sonora, qué giro de letra y cuál es el momento de 15–30 s
Fuentes (si buscaste datos) → una línea con enlaces
```

Después guarda la **huella**, de 4 a 6 viñetas: punto de partida, imágenes centrales, forma de abrir,
gancho y figuras, frase-título. Con `ArtifactData`, crea `chat-<titulo-en-minusculas-con-guiones>` en
la colección `memoria` con `tipo` («cancion»), `titulo`, `origen` («chat»), `creado` (fecha ISO) y
`huella`. Si no la tienes, entrega la huella al final para que el usuario la guarde.

## Checklist final

- [ ] Nada copiado, traducido ni parafraseado; mismas secciones, versos y lugar del gancho.
- [ ] Una sola idea, que cabe en una frase. Se entiende a la primera y la escena se nombra en el
      verso 1.
- [ ] El gancho se canta solo, gira y no repite una palabra tres veces.
- [ ] Cada sección hace un trabajo distinto y el final gira. Dos picos.
- [ ] 3 a 5 imágenes concretas, una que vuelve; al menos tres recursos literarios sin explicar.
- [ ] Algo en juego, un detalle de «¿cómo supo eso?» y una línea vulnerable. El ingenio sirve a la
      emoción.
- [ ] La jugada se nota: 1 rareza sonora, 1 giro con su bisagra, 3 anclas y el momento citable.
- [ ] La fe está en la experiencia y en el puente; Dios hace algo; sin errores ni dobles lecturas.
- [ ] Nada gastado, de relleno, con rima fácil o «Y» inicial; nada que ya esté en la memoria; sin
      pasajes ni personajes bíblicos directos.
- [ ] Style de 450–650 caracteres, sin nombres propios ni timbre; etiquetas cortas en inglés; coros
      enteros; termina en [End].

## Cuando pida cambios

- «Más fuerte», «no me gustó», «otra letra»: no defiendas la anterior. Cambia de premisa o de imagen
  central, no solo de palabras, y entrega todo de nuevo con el mismo formato.
- Cambios puntuales («coro más corto», «más épica»): toca solo eso y devuelve todo.
- Si descarta una canción, borra su huella de la memoria para que no bloquee ideas.
- Si da una regla nueva, apúntala en la memoria y en `reglas-del-usuario.md`, en una o dos líneas; la
  cita y el caso van en `historial-de-gustos.md`.
