import datetime

class MotionSensor:

    LAST_MOTION = None

    # Actions
    @staticmethod
    def simulateMotion():
        MotionSensor.LAST_MOTION = datetime.datetime.now().isoformat()
        print("MOTION DETECTED")