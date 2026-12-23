import shutil
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

LIMITE = 80                                  # % de disco que consideramos peligroso
SERVICIOS = ["ssh", "latido" , "avahi-daemon"]                # servicios que vigilamos
CARPETA = Path.home() / ".config/salud"      # carpeta privada, fuera de GitHub
ESTADO = CARPETA / "estado.txt"              # aquí recuerda el último resultado

def leer_config():
    # Lee el token y el chat ID desde telegram.env
    lineas = (CARPETA / "telegram.env").read_text().splitlines()
    return dict(l.strip().split("=", 1) for l in lineas if "=" in l)

def enviar(texto):
    # Le pide a Telegram que te mande un mensaje
    config = leer_config()
    url = f"https://api.telegram.org/bot{config['TOKEN']}/sendMessage"
    datos = urllib.parse.urlencode({"chat_id": config["CHAT_ID"], "text": texto}).encode()
    urllib.request.urlopen(url, data=datos, timeout=10)

def servicio_activo(nombre):
    r = subprocess.run(["systemctl", "is-active", "--quiet", nombre])
    return r.returncode == 0

def buscar_problemas():
    problemas = []
    disco = shutil.disk_usage("/")
    if disco.used / disco.total * 100 > LIMITE:
        problemas.append(f"Disco por encima del {LIMITE}%")
    for servicio in SERVICIOS:
        if not servicio_activo(servicio):
            problemas.append(f"Servicio caído: {servicio}")
    return problemas

ahora = "\n".join(buscar_problemas())
antes = ESTADO.read_text() if ESTADO.exists() else ""

if ahora != antes:                           # solo avisa si algo cambió
    if ahora:
        enviar("🚨 Problemas en la EliteBook:\n" + ahora)
    else:
        enviar("✅ La EliteBook volvió a la normalidad")
    ESTADO.write_text(ahora)

print("Problemas:", ahora or "ninguno")
