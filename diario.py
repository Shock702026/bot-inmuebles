"""
Revisión diaria: corre el bot de inmuebles y el de remates, uno después del
otro, y manda todo junto por Telegram, una sola vez por día (desde las 9).
Cuándo toca revisar lo decide decidir.py.
"""

import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import bot
import decidir
import remates

MARCA = decidir.MARCA
hoy = decidir.hoy


def main() -> None:
    if not decidir.toca_revisar():
        return

    if decidir.silencioso():
        os.environ["SILENCIOSO"] = "1"     # de noche: Telegram sin sonido
        print("Es de noche: los mensajes salen sin sonido.")
    total = 0
    try:
        total += bot.main() or 0
    except Exception as e:
        print(f"[!] Falló el bot de inmuebles: {e}")
        bot.send_telegram("⚠️ Hoy falló la revisión de inmuebles. Avisale a Claude.")
    try:
        total += remates.main() or 0
    except Exception as e:
        print(f"[!] Falló el bot de remates: {e}")
        bot.send_telegram("⚠️ Hoy falló la revisión de remates. Avisale a Claude.")

    if total == 0:
        bot.send_telegram("☀️ Revisión diaria hecha: hoy no hay inmuebles ni remates nuevos.")
    MARCA.write_text(hoy() + "\n", encoding="utf-8")


if __name__ == "__main__":
    for var in ("TELEGRAM_TOKEN", "TELEGRAM_CHAT_ID"):
        if not os.environ.get(var):
            sys.exit(f"Falta la variable de entorno {var}")
    main()
