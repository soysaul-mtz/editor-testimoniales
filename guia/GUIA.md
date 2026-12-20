# Guía del Editor de Testimoniales (léela completa antes de editar)

Convierte una entrevista, un testimonio o un anuncio a cámara en un video corto listo para redes: mejores partes, voz pareja, subtítulos grandes que nunca tapan la cara, transición en cada corte, tomas de stock si las hay, música bajo la voz y revisión cuadro por cuadro.

## Cómo hablarle a la persona

No es técnica. Háblale en corto y sin palabras de programador: «estoy pasando tu voz a texto», «ya tengo el plan», «estoy armando el video, tarda unos minutos». Dale opciones fáciles (2 o 3) cuando haya que decidir. No le pidas que abra archivos ni que escriba comandos.

## 0. Antes de editar: pregunta una sola vez, todo junto

- **Qué es el video:** testimonio de un cliente, entrevista, anuncio con guion. Y para qué lo quiere (reel, anuncio pagado).
- **Duración máxima** (por ejemplo 60 segundos) y si lo quiere **vertical** (por defecto) u horizontal.
- **Nombres propios** que suelen escribirse mal (su marca, apellidos).
- **Música:** si tiene canciones con derecho de uso, que las ponga en la carpeta `musica/` del editor. Sin canciones el video sale solo con la voz. Para anuncios pagados, la licencia de la canción debe permitirlo.
- **Tomas de stock** (imágenes de apoyo): si tiene un video con tomas, dónde está y después de qué palabra entran.

## 1. Transcribir y elegir las partes

Todo se corre desde `editor/` con el Python del editor (`PY`, ver `CLAUDE.md`).

```
PY transcribir.py <video> ../proyectos/<nombre> "Nombres, Marcas"
```

Deja `fuente.txt`: la voz por pedazos, con el segundo exacto y el volumen de cada uno. Léelo TODO.

- La persona a cámara suena más fuerte que quien dirige o dicta fuera de cámara (marcado `← ¿director?`): eso no va.
- Cuando repite una frase, la toma buena suele ser la última y la más fuerte.
- Elige las partes que cuentan la historia: un arranque que enganche (el resultado, el número, la frase más fuerte), el antes, el cambio y el cierre. Quita relleno y muletillas.

Escribe las partes en `proyectos/<nombre>/proyecto.json`, en el orden en que van a salir:

```json
{ "fuente": "C:/videos/entrevista.mp4", "cortes": [[62.4, 71.0], [15.2, 24.8]], "vertical": true, "duracion_max": 60, "vocabulario": "Nombre, Marca" }
```

## 2. El plan (obligatorio)

```
PY editar.py ../proyectos/<nombre> plan
```

Revisa cada corte (mueve los bordes al silencio real para no comerse palabras, recorta pausas largas, transcribe dos veces cada unión) y escribe `PLAN.md`. **Enséñale el plan TAL CUAL a la persona**, empezando con: «Esto es lo que voy a hacer con tu video, paso a paso. Revísalo y dime si algo está mal antes de que lo arme.» No armes hasta que diga «sí». Si pide cambios, edita `proyecto.json` y vuelve a correr `plan`.

## 3. Armar

```
PY editar.py ../proyectos/<nombre> armar
```

Aplica los cortes y arma `corte.mp4`: pasa el HDR de iPhone a color normal, encuadra en vertical siguiendo la cara, nivela la voz entre cortes, lee la cara en todos los fotogramas y transcribe el armado (`corte.txt`).

## 4. Escribir los subtítulos: `pages.txt`

Con `corte.txt` a la vista, escribe `proyectos/<nombre>/pages.txt`. Una frase por renglón; las líneas de la frase se separan con ` / `.

```
s: Mi marca personal / B: ha crecido / i: exponencialmente
s: Estoy por cerrar un proyecto de / B: $800 mil pesos #panel
s: Y@102.70 fui@103.06 muy@103.60 valiente@103.78
```

- `s:` línea chica · `B:` palabras clave gigantes · `i:` itálica.
- `[…]` caja de color que barre · `{…}` píldora de color.
- `palabra@seg` fuerza el segundo exacto (del armado) cuando la voz a texto se equivoca o junta frases.
- `#panel` panel claro a pantalla completa (para el número o el resultado del arranque) · `#card` tarjeta de perfil (`proyecto.json → tarjeta`).
- Corrige lo que la voz a texto escribió mal (nombres, marcas, cifras).
- **Legibilidad:** renglones `s:` cortos (hasta 22 letras si el texto va a la izquierda, hasta 30 a la derecha), de 2 a 4 renglones por frase, un solo `B:` por frase. Si un renglón deja una palabra sola, reacomoda.

## 5. Terminar

```
PY editar.py ../proyectos/<nombre> terminar
```

Hace, en orden: tiempos de cada palabra → acomodo fuera de la cara y dentro de la zona segura (parte las frases que no caben) → contraste → revisión de cortes y tomas → armado del video → mezcla a −14 LUFS → doble revisión del audio → revisión final cuadro por cuadro → entrega. **Se detiene en cuanto algo falla y dice qué.** Qué hacer:

| Se detuvo por | Qué haces |
|---|---|
| Texto encima de la cara o fuera de la zona segura | Acorta esa frase en `pages.txt` (o pártela en dos renglones) y repite `terminar` |
| Una toma de stock cruza un cambio de plano | Revisa `broll` en `proyecto.json` |
| Una unión se come una palabra | Mueve ese corte en `proyecto.json` y repite `plan` → `armar` |
| El subtítulo no coincide con lo que se oye | Oye ese segundo: si el texto está mal, corrige `pages.txt`; si está bien y el modelo de voz es el ligero, es un aviso falso: ofrece bajar la voz completa |
| Revisión final: destello, negro, cuadro congelado, audio que satura | Lee el aviso: dice el segundo exacto |

Antes de decir que quedó, **mira las hojas `revision_final/hoja_*.jpg`** (marco rojo = problema) y saca cuadros de prueba en 6 a 10 momentos (cortes, tomas, cierre):

```
NODE render.mjs ../proyectos/<nombre> stills 2,8,15
```

## 6. Entregar

Dile a la persona, en corto: dónde quedó el video, cuánto dura, qué se revisó solo y cualquier aviso que quedó (por ejemplo, la licencia de la música). Cambios rápidos:

- «Súbele a la música» → `PY mezcla.py ../proyectos/<nombre> <volumen>` (rehace solo el audio).
- Cambiar un texto → edita `pages.txt` y repite `terminar`.

## proyecto.json: lo que puedes cambiar

| Campo | Uso |
|---|---|
| `fuente`, `cortes` | Video crudo y `[[inicio, fin], …]` en el orden del armado (un tercer dato en un corte = otro video) |
| `vertical` | `true` = 1080 × 1920 con zona segura de Instagram; `false` = horizontal |
| `lado` | Lado del texto en horizontal: `auto` (opuesto a la cara), `derecha`, `izquierda` |
| `centro_y`, `tam_chica`, `vineta` | Altura del bloque de texto, tamaño de la línea chica, degradado oscuro del lado del texto |
| `vocabulario` | Nombres propios para la voz a texto |
| `intactos` | Números de los cortes cuyas pausas no se recortan (silencios a propósito) |
| `broll_auto` | `{"fuente": "stock.mp4", "despues_de": "Apellido", "n": 8, "dur": 0.26}`: ráfaga de tomas de stock después de esa palabra |
| `flecha` | `{}` = flecha hacia abajo cuando dice «clic», «botón» o «enlace» |
| `musica`, `musica_desde`, `sin_musica` | Archivo o carpeta de canciones; desde qué segundo de la canción; entregar sin música |
| `color` | `false` apaga la corrección de color por la piel |
| `sin_zoom`, `sin_transicion` | Transición solo con desenfoque; cortes sin transición |
| `duracion_max`, `pausa_max`, `min_pagina`, `lufs`, `cola` | Ver `editor/plantilla.json` (valores por defecto) |
| `salida` | Dónde se copia el video final |

## Tomas de stock que la persona metió por su cuenta (opcional)

Si la persona edita el video por fuera y mete sus propias tomas (`… PRE SUBS V1.mp4`): `PY v1.py ../proyectos/<nombre> "<video V1>"` encuentra las tomas → mira `tomas_*.jpg` → `NODE render.mjs ../proyectos/<nombre> v1 stills …` → `NODE render.mjs ../proyectos/<nombre> v1`.

## Lo que el editor revisa solo (y por qué)

- **Palabras cortadas:** cada borde se mueve al silencio real; cada corte se transcribe exacto y con medio segundo de más, y cada unión se vuelve a transcribir en el armado.
- **Pausas:** ninguna dura más de 0.35 s, salvo los cortes en `intactos`.
- **Voz pareja:** cada corte se nivela a la mediana de todos; el final queda a −14 LUFS.
- **Texto:** nunca encima de la cara (se lee en todos los fotogramas), dentro de la zona segura de Instagram (x 42–900, y 262–1540), sin pisar la flecha.
- **Tomas de stock:** nunca cruzan un cambio de plano ni dejan rebanadas de la persona.
- **Final:** imagen real después de la última palabra y fundido que empieza justo antes de que termine de hablar.
