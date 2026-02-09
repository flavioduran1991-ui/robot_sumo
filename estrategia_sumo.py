import motores
import sensores
import utime

UMBRAL_OPONENTE = 35  # cm

def combate():
    while True:
        d = sensores.distancia_cm()

        # Si detecta oponente → atacar
        if d < UMBRAL_OPONENTE:
            motores.adelante(65000)
            utime.sleep_ms(50)
            continue

        # Si no detecta → buscar girando
        motores.izquierda(45000)
        utime.sleep_ms(50)
