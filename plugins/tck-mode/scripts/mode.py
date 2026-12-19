"""Activa un arnés en la carpeta actual y desactiva los demás.

Escribir enabledPlugins no basta: un plugin que no está descargado no carga. Por eso el arnés
elegido se instala con la CLI (scope project, que también lo activa en .claude/settings.json).
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CATALOGO = "paco-tck-catalog"
ARNESES = ("code-factory", "implementer-reviewer")  # el modo es el nombre del plugin del catálogo

modo = sys.argv[1] if len(sys.argv) > 1 else ""
if modo not in (*ARNESES, "ninguno"):
    sys.exit(f"Modo desconocido: {modo!r}. Opciones: {', '.join(ARNESES)}, ninguno")

if modo != "ninguno":
    r = subprocess.run([shutil.which("claude") or "claude", "plugin", "install", f"{modo}@{CATALOGO}",
                        "--scope", "project"], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"No se pudo instalar {modo}: {(r.stdout + r.stderr).strip()}")

ruta = Path.cwd() / ".claude" / "settings.json"
datos = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
activos = datos.setdefault("enabledPlugins", {})
for arnes in ARNESES:
    activos[f"{arnes}@{CATALOGO}"] = arnes == modo

# Los marketplaces de terceros no se auto-actualizan por defecto: sin esto el arnés se queda en la versión instalada.
mercado = datos.setdefault("extraKnownMarketplaces", {}).setdefault(
    CATALOGO, {"source": {"source": "github", "repo": f"PacoTCK/{CATALOGO}"}})
mercado["autoUpdate"] = True

ruta.parent.mkdir(exist_ok=True)
ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{ruta}: modo {modo}")

# Activar el arnés implica querer el ciclo SDD: crea sdd/ ya, sin esperar a la próxima sesión.
if modo == "code-factory" and not (Path.cwd() / "sdd").exists():
    lista = json.loads(subprocess.run([shutil.which("claude") or "claude", "plugin", "list", "--json"],
                                      capture_output=True, text=True).stdout or "[]")
    ruta_plugin = next((e["installPath"] for e in lista if e["id"] == f"{modo}@{CATALOGO}"
                        and Path(e.get("projectPath", "")).resolve() == Path.cwd().resolve()), None)
    if ruta_plugin:
        r = subprocess.run([sys.executable, str(Path(ruta_plugin) / "tools" / "harness.py"), "init", "--no-wiring"],
                           capture_output=True, text=True, env={**os.environ, "HARNESS_HOME": ruta_plugin})
        print(("sdd/ creado" if r.returncode == 0 else f"No se pudo crear sdd/: {(r.stdout + r.stderr).strip()}"))
    else:
        print("sdd/ se creará al abrir una sesión nueva")
