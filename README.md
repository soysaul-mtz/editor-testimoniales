# Editor de Testimoniales

Pásale a Claude una entrevista, un testimonio de cliente o un anuncio grabado a cámara y te regresa el video corto ya editado: las mejores partes, subtítulos grandes que nunca tapan la cara, música por debajo de la voz y todo revisado cuadro por cuadro.

Es el editor de testimoniales de Saúl Martínez para Claude. Primero pasa la voz a texto y te propone qué partes usar; te enseña el plan y, cuando dices que sí, corta sin comerse palabras, quita las pausas largas, empareja el volumen de la voz, pasa el HDR del iPhone a color normal, encuadra en vertical siguiendo la cara, pone los subtítulos palabra por palabra dentro de la zona segura de Instagram y mezcla la música. Todo corre en tu compu: tus videos no se suben a ningún lado.

Funciona en **Mac** y en **Windows** (sin Ubuntu).

## Instalar: pega esto en Claude

```
Lee https://raw.githubusercontent.com/soysaul-mtz/editor-testimoniales/main/INSTALAR.md
y sigue sus instrucciones al pie de la letra.
```

Si te pasaron la carpeta en un zip, descomprímela y dile a Claude: `Lee INSTALAR.md de la carpeta <ruta> y síguelo al pie de la letra`.

Claude revisa tu compu, baja el editor, lo instala y arma un video de prueba para confirmar que todo funciona. Tarda de 5 a 10 minutos, casi todo en descargas (cerca de 1 GB). Todo queda dentro de la carpeta del editor: no pide contraseña de administrador ni instala programas en tu sistema.

## Qué necesitas

- **Mac con chip Apple** (M1 o más nuevo, macOS 13 o más nuevo) **o Windows 10/11 de 64 bits**.
- **Claude** (la app de escritorio o Claude Code) con tu cuenta.
- **Google Chrome.** En Windows también sirve Microsoft Edge, que ya viene instalado. En Mac, si no lo tienes, el instalador baja uno propio.
- **6 GB libres** en el disco e internet para la instalación.

Opcional, cuando tú quieras:

- **Canciones** que tengas derecho a usar, en la carpeta `musica/`. Sin canciones, el video sale solo con tu voz.
- **La voz a texto completa** (1.6 GB). El editor trae una versión ligera con la que ya puedes editar; la completa escribe mejor los nombres y se equivoca menos al revisar los cortes. Pídela cuando quieras: «baja la voz completa».

## Cómo se usa

Abre Claude y dile qué quieres, con la ruta de tu video:

```
Edita este testimonial con el Editor de Testimoniales: /ruta/entrevista.mp4 · máximo 60 segundos
Saca las mejores partes de esta entrevista y enséñame el plan: /ruta/video.mov
Mete tomas de /ruta/stock.mp4 después de que dice "Monterrey"
Súbele a la música y cambia "ha crecido" por "se duplicó"
```

Lo que pasa después:

1. Pasa la voz a texto por pedazos y marca las tomas repetidas y las voces que no son de quien está a cámara.
2. Te propone las mejores partes y te enseña el **plan**: qué usa, en qué orden, cuánto dura y qué necesita que revises. No arma nada hasta que dices que sí.
3. Corta sin comerse palabras, quita pausas largas, empareja la voz y pasa el HDR a color normal.
4. Escribe los subtítulos (línea chica + palabras clave gigantes) y los acomoda fuera de tu cara y dentro de la zona segura de Instagram.
5. Arma el video, mezcla el audio a volumen de redes y lo **revisa**: cortes, texto contra la cara en cada fotograma, lo que se oye contra lo que dice el subtítulo y el video terminado cuadro por cuadro.
6. Te deja el video final en la carpeta del proyecto (1080 × 1920).

Un testimonial de un minuto tarda unos minutos en una Mac con chip Apple; en Windows, varias veces más (en una compu con 8 GB de memoria, cierra el navegador mientras edita).

## Qué trae

| Carpeta | Para qué |
|---|---|
| `editor/` | El editor: `transcribir`, y `editar.py` con sus tres pasos (`plan`, `armar`, `terminar`), la mezcla y las revisiones |
| `guia/` | Lo que Claude lee antes de editar: el flujo, cómo se escriben los subtítulos y qué hacer cuando una revisión se detiene |
| `plataforma/` | Lo que cambia entre sistemas: en Mac la visión es la de Apple; en Windows, MediaPipe y OpenCV |
| `musica/` | Tus canciones |
| `skill/` | La skill que hace que cualquier conversación nueva de Claude sepa usar el editor |

Tus videos quedan en `proyectos/<nombre>/`.

## Si algo falla

- **Primero:** pídele a Claude «verifica la instalación del Editor de Testimoniales». Corre `sh instalar.sh verificar` (Mac) o `powershell -ExecutionPolicy Bypass -File instalar.ps1 verificar` (Windows); cada ✗ trae a la derecha cómo arreglarlo.
- **Se cortó el internet a media instalación:** vuelve a correr el instalador; sigue donde se quedó.
- **Windows dice que la carpeta tiene acentos o «ñ»:** mueve el editor a una ruta simple, como `C:\editor-testimoniales`, y repite el instalador.
- **Un antivirus bloquea `ffmpeg.exe` o `node.exe`:** permite la carpeta del editor y repite el instalador.
- **El video se ve lavado o gris:** viene en HDR (iPhone o DJI). El editor lo convierte solo al armar; pásale siempre el original.
- **Un nombre sale mal escrito o avisa de palabras cortadas que no lo son:** pídele «baja la voz completa».
- **La compu va lenta:** el editor trabaja con prioridad baja y hace un proceso pesado a la vez. Cierra otros programas pesados.
- **Actualizar:** pídele a Claude «actualiza el Editor de Testimoniales». No toca tus proyectos, tu música ni tus datos.

## Estado de las pruebas

Probado de punta a punta en Mac con chip Apple. La ruta de Windows (visión con MediaPipe y OpenCV, voz a texto con faster-whisper) se probó corriéndola en una Mac; **todavía no se ha probado en una PC con Windows**. Si algo falla ahí, el mensaje de error le dice a Claude qué pieza fue.

## Licencia

Sistema de Saúl Martínez, con licencia MIT: úsalo, modifícalo y compártelo libremente; los videos que hagas son tuyos. Detalle en [`LICENCIA.md`](LICENCIA.md).
