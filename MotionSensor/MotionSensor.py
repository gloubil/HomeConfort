from time import time

class MotionSensor:

    LAST_MOTION = None

    # Actions
    @staticmethod
    def simulateMotion():
        MotionSensor.LAST_MOTION = time()