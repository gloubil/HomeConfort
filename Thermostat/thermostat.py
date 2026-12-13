from random import randint
from datetime import datetime, timedelta

class Thermostat:

    TEMPERATURE = randint(15,23)
    TARGET = randint(15,23)
    MODE = "off"
    LAST_SIMULATION = None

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
        def trueSimulate():
            if Thermostat.MODE == "heat" and Thermostat.TEMPERATURE < 40:
                Thermostat.TEMPERATURE += randint(0,10) / 100
            elif Thermostat.MODE == "off" and Thermostat.TEMPERATURE > 15:
                Thermostat.TEMPERATURE -= randint(0,2) / 100
            elif Thermostat.MODE == "eco" and Thermostat.TEMPERATURE < Thermostat.TARGET:
                Thermostat.TEMPERATURE += randint(0,3) / 100
        if Thermostat.LAST_SIMULATION == None:
            Thermostat.LAST_SIMULATION = datetime.now()
            trueSimulate()
        elif (datenow:=datetime.now()) - Thermostat.LAST_SIMULATION > timedelta(seconds=1):
            Thermostat.LAST_SIMULATION = datenow
            trueSimulate()