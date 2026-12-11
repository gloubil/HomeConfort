from random import randint

class Thermostat:

    TEMPERATURE = randint(15,23)
    TARGET = randint(15,23)
    MODE = "off"

    # Actions
    @staticmethod
    def setTarget(value):
        Thermostat.TARGET = value
        print(f"NEW TARGET {value}")

    @staticmethod
    def setOff():
        Thermostat.MODE = "off"
        print("MODE OFF")

    @staticmethod
    def setHeat():
        Thermostat.MODE = "heat"
        print("MODE HEAT")


    @staticmethod
    def setEco():
        Thermostat.MODE = "eco"
        print("MODE ECO")


    # Events
    @staticmethod
    def getTargetReached():
        return abs(Thermostat.TEMPERATURE-Thermostat.TARGET) < 0.3

    # Simulation
    @staticmethod
    def simulate():
        if Thermostat.MODE == "heat" and Thermostat.TEMPERATURE < 40:
            Thermostat.TEMPERATURE += randint(0,10) / 100
        elif Thermostat.MODE == "off" and Thermostat.TEMPERATURE > 15:
            Thermostat.TEMPERATURE -= randint(0,2) / 100
        elif Thermostat.MODE == "eco" and Thermostat.TEMPERATURE < Thermostat.TARGET:
            Thermostat.TEMPERATURE += randint(0,3) / 100