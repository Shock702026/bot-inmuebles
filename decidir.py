"""
¿Toca hacer la revisión diaria ahora?

GitHub intenta correr la revisión una vez por hora. Solo la primera que corre
después de las 9 (hora de Uruguay) hace la revisión del día; las demás no hacen
nada. Las ejecuciones a mano (Run workflow) revisan siempre.
No usa librerías externas, así se decide sin instalar nada.
"""

import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HORA_DESDE = 9
MARCA = Path(__file__).parent / "ultima_revision.txt"
ZONA = ZoneInfo("America/Montevideo")


def hoy() -> str:
    return datetime.now(ZONA).date().isoformat()


def toca_revisar() -> bool:
    if os.environ.get("GITHUB_EVENT_NAME") != "schedule":
        return True
    ahora = datetime.now(ZONA)
    if ahora.hour < HORA_DESDE:
        print(f"Son las {ahora:%H:%M}: la revisión del día se hace desde las {HORA_DESDE}.")
        return False
    if MARCA.exists() and MARCA.read_text().strip() == hoy():
        print("La revisión de hoy ya se hizo.")
        return False
    return True


if __name__ == "__main__":
    correr = toca_revisar()
    print("Toca revisar:", correr)
    salida = os.environ.get("GITHUB_OUTPUT")
    if salida:
        with open(salida, "a") as f:
            f.write(f"correr={'true' if correr else 'false'}\n")
