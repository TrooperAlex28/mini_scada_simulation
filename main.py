import time
from machine import Machine
from logger import log_event

machine = Machine()

while True:

    temperature = machine.lire_temperature()
    vibration = machine.lire_vibration()
    piece = machine.capteur_presence()

    machine.verifier_panne(temperature, vibration)

    if machine.etat == "RUN" and piece:

        resultat = machine.capteur_qualite()

        if resultat == "OK":
            machine.compteur_production += 1
        else:
            log_event(
                "DEFAUT QUALITE",
                machine.etat,
                temperature,
                vibration,
                machine.compteur_production,
            )

    if machine.etat == "FAULT":
        log_event(
            "PANNE MACHINE",
            machine.etat,
            temperature,
            vibration,
            machine.compteur_production,
        )

    print("Etat:", machine.etat)
    print("Temp:", round(temperature, 2))
    print("Vib :", round(vibration, 2))
    print("Compteur:", machine.compteur_production)
    print("-------------------------")

    time.sleep(1)
