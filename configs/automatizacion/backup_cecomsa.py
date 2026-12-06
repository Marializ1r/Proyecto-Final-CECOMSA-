"""Respaldo de configuraciones CECOMSA (Netmiko).

Uso:
    pip install netmiko
    export CECOMSA_USER=<usuario>
    export CECOMSA_PASS=<contraseña>
    python backup_cecomsa.py
Las credenciales NO deben guardarse en el repositorio.
"""
import datetime
import os

from netmiko import ConnectHandler

USUARIO = os.environ["CECOMSA_USER"]
CLAVE = os.environ["CECOMSA_PASS"]

DISPOSITIVOS = {
    "R-HQ": "172.16.254.1",
    "DSW1-HQ": "172.16.254.2",
    "R-STI": "172.16.254.9",
    "R-ROM": "172.16.48.1",
}

carpeta = f"Respaldos_{datetime.datetime.now():%Y-%m-%d}"
os.makedirs(carpeta, exist_ok=True)
print(f"Iniciando respaldo de {len(DISPOSITIVOS)} equipos...")

for nombre, ip in DISPOSITIVOS.items():
    conexion = None
    try:
        print(f"Conectando a {nombre} ({ip})...")
        conexion = ConnectHandler(device_type="cisco_ios", host=ip, username=USUARIO, password=CLAVE, secret=CLAVE)
        conexion.enable()
        config = conexion.send_command("show running-config")
        with open(os.path.join(carpeta, f"{nombre}_backup.txt"), "w", encoding="utf-8") as f:
            f.write(config)
        print(f"Respaldo de {nombre} guardado correctamente.")
    except Exception as e:  # noqa: BLE001
        print(f"Error conectando a {nombre}: {e}")
    finally:
        if conexion is not None:
            conexion.disconnect()

print("Proceso de respaldo finalizado.")
