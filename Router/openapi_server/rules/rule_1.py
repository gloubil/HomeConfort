from openapi_server.rules.base_rule import BaseRule
import requests as req
import datetime

class Rule1(BaseRule):
    """
        Motion-based lighting
        Trigger : motion
        Effect : activate lamp
        end : no motion after 10s
    """

    def __init__(self):
        self.activation_timestamp = datetime.datetime(1971, 1, 1)
        self.delay = datetime.timedelta(seconds=10)

    def trigger(self, body):
        data = body.get("data", {})
        return data.get("motion", False)


    def effect(self, body):
        self.activation_timestamp = datetime.datetime.now()
        things = body.get("things", [])
        for thing in things:
            if thing.get("model", "") == "lamp":
                url = f"http://localhost:8080/things/{thing.get("id")}/actions/on"
                response = req.post(url=url, json={})

    def end(self, body):
        time_since_last_motion = datetime.datetime.now() - self.activation_timestamp
        if datetime.datetime.now() - self.activation_timestamp > self.delay :
            things = body.get("things", [])
            for thing in things:
                if thing.get("model", "") == "lamp":
                    url = f"http://localhost:8080/things/{thing.get("id")}/actions/off"
                    response = req.post(url=url, json={})
            return True
        return False