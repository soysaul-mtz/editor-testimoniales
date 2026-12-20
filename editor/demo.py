"""Video de prueba de la instalación (lo corre `instalar verificar`). No lleva a nadie a cámara: fabrica un video de colores
con tonos y lo pasa por las piezas reales del editor (corte, lectura de caras, voz a texto, subtítulos, armado y mezcla).
Si esto termina con proyectos/demo/final.mp4, la compu puede editar.
"""
import sys, os, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import conf

D = os.path.join(conf.RAIZ, "proyectos", "demo"); shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
P = lambda f: os.path.join(D, f)
run = lambda c: subprocess.run(c, check=True, cwd=conf.HERE)
print("▸ video de colores (8 s)", flush=True)
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "gradients=s=1080x1920:r=30:d=8:c0=0x1f2a44:c1=0x7a4b2a:speed=0.02",
     "-f", "lavfi", "-i", "sine=f=220:d=8", "-af", "volume=0.25,tremolo=f=3:d=0.9", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", P("fuente.mp4")])
json.dump({"fuente": P("fuente.mp4"), "cortes": [[0.5, 3.2], [4.2, 7.0]], "vertical": True, "sin_musica": True, "color": False,
           "lado": "derecha"}, open(P("proyecto.json"), "w"), ensure_ascii=False, indent=1)
print("▸ corte + caras + voz a texto", flush=True)
run([conf.PY, os.path.join(conf.HERE, "armar.py"), D])
open(P("pages.txt"), "w").write("s: Tu@0.30 editor@0.70 / B: ya@1.10 funciona@1.50\n"
                                "s: Pásale@3.00 un@3.30 video@3.60 / i: a@4.00 Claude@4.30\n")
print("▸ subtítulos", flush=True)
run([conf.PY, os.path.join(conf.HERE, "alinear.py"), D])
print("▸ armado y mezcla", flush=True)
run([conf.NODE, os.path.join(conf.HERE, "render.mjs"), D])
print("✓ video de prueba:", P("final.mp4"))
