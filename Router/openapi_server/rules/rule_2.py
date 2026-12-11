from openapi_server.rules.base_rule import BaseRule
import requests as req
from time import sleep

class Rule2(BaseRule):
    """
        Temperature confort
        Trigger : motion and temperature < 19
        Effect : thermostat mode heat and target to 19
        End : on targetReached and mode heat -> mode off
    """

    def __init__(self):
        self.temp_threshold = 19
        self.motion = False
        self.targetReached = False

    def trigger(self, body):
        data = body.get("data", {})
        motion = data.get("motion", False)
        targetReached = data.get("targetReached", False)
        self.motion = motion
        self.targetReached = targetReached
        if targetReached:
            print("TARGET REACHED EVENT")
        things = body.get("things", [])
        if motion:
            for thing in things:
                if thing.get("model", "") == "thermostat":
                    url = f"http://localhost:8080/things/{thing.get("id")}/properties/temperature"
                    response = req.get(url=url)
                    temperature = response.json().get("temperature")
                    return float(temperature) < self.temp_threshold
        return targetReached
                

    def effect(self, body):
        if self.motion:
            things = body.get("things", [])
            for thing in things:
                if thing.get("model", "") == "thermostat":
                    url = f"http://localhost:8080/things/{thing.get("id")}/actions/setHeat"
                    response = req.post(url=url, json={})
                    url = f"http://localhost:8080/things/{thing.get("id")}/actions/setTarget"
                    response = req.post(url=url, json={"target" : 19})

    def end(self, body):
        if self.targetReached:
            things = body.get("things", [])
            for thing in things:
                if thing.get("model", "") == "thermostat":
                    print("SETTING THERMOSTAT OFF")
                    url = f"http://localhost:8080/things/{thing.get("id")}/actions/setOff"
                    response = req.post(url=url, json={})
            return True
        # SIMULATING THERMOSTAT
        things = body.get("things", [])
        for thing in things:
                if thing.get("model", "") == "thermostat":
                    print("SIMULATING THERMOSTAT")
                    url = f"http://localhost:8080/things/{thing.get("id")}/actions/simulate"
                    response = req.post(url=url, json={})
        return False