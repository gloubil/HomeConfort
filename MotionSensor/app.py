from MotionSensor import MotionSensor
from flask import Flask, request
import requests as req
from random import randint
import threading

app = Flask("motionSensor")

success_message = {"success" : True}

ROUTER_PORT = 8080
PORT = 8083
GATEWAY_ON = False


registration_body = {
    "name" : "HomeMotionSensor",
    "baseUrl" : f"http://localhost:{PORT}",
    "model" : "motionSensor"
} 

def send_event(data):
    req.post(url=f"http://localhost:{ROUTER_PORT}/events", json=data)

@app.route("/motion", methods=["POST"])
def motion():
    MotionSensor.simulateMotion()
    data={"model" : "motionSensor"}
    data["lastMotion"] = MotionSensor.LAST_MOTION
    data["motion"] = True
    if GATEWAY_ON:
        thread = threading.Thread(target=send_event, args=(data,), daemon=True)
        thread.start()
    return success_message, 200

@app.route("/simulate", methods=["POST"])
def simulate():
    global GATEWAY_ON
    data={"model" : "motionSensor"}
    data["lastMotion"] = MotionSensor.LAST_MOTION
    if randint(1,100) <= 30:
        motion()
    return data, 200


@app.route("/properties", methods=["GET"])
def getProperties():
    return {"properties" : ["lastMotion"]}, 200

@app.route("/actions", methods=["GET"])
def getActions():
    return {"actions" : [{"name" : "motion", "type" : "push"}]}, 200

@app.route("/lastMotion", methods=["GET"])
def getLastMotion():
    return {"lastMotion" : MotionSensor.LAST_MOTION}, 200


if __name__ == "__main__":
    print("Initialisation...")
    print("Registering to the gateway")
    response = req.post(url=f"http://localhost:{ROUTER_PORT}/things", json=registration_body)
    thing = response.json()
    print(f"REGISTERED AS A THING WITH ID : {thing.get("id")}")
    GATEWAY_ON = True
    app.run(port=PORT)