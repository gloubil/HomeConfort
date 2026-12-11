from random import randint

class Lamp:

    MODE = "OFF"
    BRIGHTNESS = 50

    # Actions
    @staticmethod
    def toggle(mode:bool):
        Lamp.MODE = mode
        print(f"LAMP {mode}")

    @staticmethod
    def setBrightness(val : int):
        if 0 > val:
            val = 0
        elif 100 < val :
            val = 100
        Lamp.BRIGHTNESS = val
        print(f"LAMP BRIGHTNESS {val}")

        