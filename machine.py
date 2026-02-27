import random

class Machine:

    def __init__(self):
        self.compteur_production = 0
        self.etat = "RUN"

    def lire_temperature(self):
        return random.uniform(60, 95)

    def lire_vibration(self):
        return random.uniform(0.2, 1.6)

    def capteur_presence(self):
        return random.choice([0, 1, 1, 1])

    def capteur_qualite(self):
        return random.choice(["OK", "OK", "OK", "DEFECT"])

    def verifier_panne(self, temperature, vibration):
        if temperature > 90 or vibration > 1.4:
            self.etat = "FAULT"
        else:
            self.etat = "RUN"

def convoyeur():
    return Machine()

def presse():
    return Machine()