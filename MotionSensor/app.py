from MotionSensor import MotionSensor
from flask import Flask, request
import requests as req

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


@app.route("/motion", methods=["POST"])
def motion():
    MotionSensor.simulateMotion()
    return success_message, 200

@app.route("/simulate", methods=["POST"])
def simulate():
    global GATEWAY_ON
    data={"model" : "motionSensor"}
    data["lastMotion"] = MotionSensor.LAST_MOTION
    if GATEWAY_ON:
        req.post(url=f"http://localhost:{ROUTER_PORT}/events", json=data)
    return data, 200


@app.route("/properties", methods=["GET"])
def getProperties():
    return {"properties" : ["lastMotion"]}, 200

@app.route("/actions", methods=["GET"])
def getProperties():
    return {"actions" : ["motion"]}, 200

@app.route("/lastMotion", methods=["GET"])
def getLastMotion():
    return {"lastMotion" : MotionSensor.LAST_MOTION}, 200


if __name__ == "__main__":
    print("Initialisation...")
    print("Registering to the gateway")
    # response = req.post(url=f"http://localhost:{ROUTER_PORT}/thing", json=registration_body)
    # GATEWAY_ON = True
    app.run(port=PORT)