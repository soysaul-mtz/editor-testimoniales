# Instalar el Editor de Testimoniales · instrucciones para Claude

Vas a instalar un editor de video en la compu de una persona que **no es técnica**. Háblale simple («estoy bajando las herramientas, son unos minutos»), avísale antes de cada ventana de permiso («te va a salir una ventana, elige Permitir») y no le pidas que abra la Terminal ni que edite archivos. Todo se instala **dentro de la carpeta del editor**: no hace falta contraseña de administrador.

## 1. Revisa la compu

| | Mac | Windows |
|---|---|---|
| Equipo | Chip Apple: `uname -m` da `arm64` | 64 bits (Intel o AMD) |
| Sistema | macOS 13 o más nuevo: `sw_vers -productVersion` | Windows 10 u 11 |
| Disco | 6 GB libres | 6 GB libres |
| Navegador | Chrome; si falta, el instalador baja uno propio | Chrome o Edge (Edge ya viene) |

Si no cumple (Mac con Intel, Windows de 32 bits), dilo claro y detente. En Windows **no** hace falta Ubuntu ni WSL.

En Windows revisa además la memoria (`(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB`). Con 8 GB o menos sí funciona, pero dile a la persona que cierre el navegador y los programas pesados mientras se edita, y que los videos van a tardar varias veces lo que duran.

## 2. Baja el editor

Si la persona ya tiene la carpeta (le pasaron un zip y lo descomprimió; adentro está `instalar.py`), usa esa y salta al paso 3.

**Mac**
```
mkdir -p ~/editor-testimoniales && curl -L https://github.com/soysaul-mtz/editor-testimoniales/archive/refs/heads/main.tar.gz | tar -xz --strip-components 1 -C ~/editor-testimoniales
```

**Windows** (PowerShell). Si la carpeta de usuario tiene acentos, «ñ» u otros símbolos, usa `C:\editor-testimoniales` en vez de `$env:USERPROFILE\editor-testimoniales`.
```
$d = "$env:USERPROFILE\editor-testimoniales"; New-Item -ItemType Directory -Force $d | Out-Null
curl.exe -L https://github.com/soysaul-mtz/editor-testimoniales/archive/refs/heads/main.tar.gz -o "$env:TEMP\editor-testimoniales.tar.gz"
tar -xzf "$env:TEMP\editor-testimoniales.tar.gz" --strip-components 1 -C $d
```

Para **actualizar** se corre lo mismo encima: no toca `config/`, `proyectos/` ni `musica/`. Después repite el paso 3.

## 3. Instala

Desde la carpeta del editor:

- **Mac:** `sh instalar.sh`
- **Windows:** `powershell -ExecutionPolicy Bypass -File instalar.ps1`

Tarda de 5 a 10 minutos y baja cerca de 1 GB (la mitad es el modelo ligero que pasa la voz a texto). Córrelo **en segundo plano** y avísale a la persona que puede seguir usando su compu. Hace 7 pasos y cada uno termina con ✓. Si se corta el internet, córrelo otra vez: sigue donde se quedó. Si un paso marca ✗, lee el mensaje: dice qué hacer.

## 4. Configura: sus datos y la voz

### Sus datos

Pregúntale **en un solo mensaje**, con palabras simples, y con sus respuestas crea `config/kit.json`:

```json
{
  "nombre": "Nombre Apellido",
  "handle": "@su_usuario",
  "idioma": "es",
  "nombres": ["Nombres propios y marcas que suele decir"],
  "musica": ""
}
```

- `idioma`: el idioma en que habla en sus videos (`es`, `en`…).
- `nombres`: ayudan a que el texto escriba bien su nombre, su marca y los nombres que repite.
- `musica`: una carpeta o un archivo con canciones que tenga derecho a usar. Vacío = usa la carpeta `musica/` del editor; si no hay canciones, el video sale solo con la voz.

### La voz completa (se ofrece; para testimoniales, recomiéndala)

El editor ya quedó listo para trabajar con un modelo ligero que pasa la voz a texto. Existe uno más completo que pesa **1.6 GB**. Este editor revisa dos veces cada corte contra lo que se oye, así que con el modelo ligero salen más avisos falsos de «palabra cortada» y más nombres mal escritos. Ofréceselo así:

> «Tu editor ya está listo. Puedo bajar además la versión completa de la voz a texto: pesa 1.6 GB y hace que el texto de tus videos salga más exacto y que yo me equivoque menos al cortar. En una compu con poca memoria tarda más en cada video. ¿La bajo ahora o probamos primero con un video?»

- **No la presentes como obligatoria:** el editor trabaja sin ella.
- Si dice que sí: `sh instalar.sh voz-completa` en Mac, `powershell -ExecutionPolicy Bypass -File instalar.ps1 voz-completa` en Windows, en segundo plano. Desde ese momento el editor la usa solo.
- Si dice que no o que después: sigue con el paso 5. Puede pedirla cuando quiera («baja la voz completa»).

## 5. Prueba

- **Mac:** `sh instalar.sh verificar`
- **Windows:** `powershell -ExecutionPolicy Bypass -File instalar.ps1 verificar`

Revisa cada pieza y arma un video de prueba de 6 segundos (`proyectos/demo/final.mp4`): es un fondo de colores con dos subtítulos, sin nadie a cámara, y pasa por las mismas piezas que un video real (corte, lectura de caras, voz a texto, subtítulos, armado y mezcla). Cada ✗ trae a la derecha cómo arreglarlo. Cuando diga «Todo funciona», enséñale el video de prueba a la persona.

## 6. Cierra

El instalador ya dejó la skill `editor-testimoniales` en `~/.claude/skills/`, con la ruta del editor: cualquier conversación nueva sabe editar. Dile a la persona, en dos líneas:

- que ya quedó instalado y dónde está la carpeta;
- cómo se usa: «Edita este testimonial con el Editor de Testimoniales» y la ruta del video (o arrastrarlo al chat);
- que si quiere música, ponga sus canciones en la carpeta `musica/` del editor;
- si no bajó la voz completa, que puede pedirla cuando quiera.

Para editar, lee `CLAUDE.md` y `guia/GUIA.md` completa.
