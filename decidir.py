"""
¿Toca hacer la revisión diaria ahora?

GitHub tendría que intentar la revisión una vez por hora, pero en la práctica
la dispara más o menos una vez por día y a cualquier hora. Por eso la primera
que corre en el día hace la revisión, sea la hora que sea; las demás no hacen
nada. Si cae de noche (antes de las 9 o desde las 22) los mensajes llegan sin
sonido. Las ejecuciones a mano (Run workflow) revisan siempre.
No usa librerías externas, así se decide sin instalar nada.
"""

import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HORA_DESDE = 9      # antes de esta hora los mensajes llegan sin sonido
HORA_HASTA = 22     # y desde esta también
MARCA = Path(__file__).parent / "ultima_revision.txt"
ZONA = ZoneInfo("America/Montevideo")


def hoy() -> str:
    return datetime.now(ZONA).date().isoformat()


def toca_revisar() -> bool:
    if os.environ.get("GITHUB_EVENT_NAME") != "schedule":
        return True
    if MARCA.exists() and MARCA.read_text().strip() == hoy():
        print("La revisión de hoy ya se hizo.")
        return False
    return True


def silencioso() -> bool:
    """De noche los avisos llegan sin sonido."""
    h = datetime.now(ZONA).hour
    return h < HORA_DESDE or h >= HORA_HASTA


if __name__ == "__main__":
    correr = toca_revisar()
    print("Toca revisar:", correr)
    salida = os.environ.get("GITHUB_OUTPUT")
    if salida:
        with open(salida, "a") as f:
            f.write(f"correr={'true' if correr else 'false'}\n")
