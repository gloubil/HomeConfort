from time import time

class MotionSensor:

    LAST_MOTION = None

    # Actions
    @staticmethod
    def simulateMotion():
        MotionSensor.LAST_MOTION = time()

    # Events
    @staticmethod
    def motion():
        return Thermostat.TEMPERATURE > Thermostat.TARGET

    # Simulation
    @staticmethod
    def simulate():
        if Thermostat.MODE == "heat" and Thermostat.TEMPERATURE < 40:
            Thermostat.TEMPERATURE += randint(0,10) / 100
        elif Thermostat.MODE == "off" and Thermostat.TEMPERATURE > 15:
            Thermostat.TEMPERATURE -= randint(0,2) / 100
        elif Thermostat.MODE == "eco" and Thermostat.TEMPERATURE < Thermostat.TARGET:
            Thermostat.TEMPERATURE += randint(0,3) / 100