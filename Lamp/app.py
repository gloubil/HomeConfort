from Lamp import Lamp
from flask import Flask, request
import requests as req

app = Flask("lamp")

success_message = {"success" : True}

ROUTER_PORT = 8080
PORT = 8082
GATEWAY_ON = False


registration_body = {
    "name" : "HomeLamp",
    "baseUrl" : f"http://localhost:{PORT}",
    "model" : "lamp"
} 


@app.route("/toggle", methods=["POST"])
def toggle():
    mode = request.get_json().get("mode")
    Lamp.toggle(mode)
    return success_message, 200

@app.route("/setBrightness", methods=["POST"])
def setBrightness():
    val = request.get_json().get("val")
    Lamp.setBrightness(val)
    return success_message, 200

@app.route("/simulate", methods=["POST"])
def simulate():
    global GATEWAY_ON
    data={"model" : "lamp"}
    data["on"] = Lamp.ON
    data["brightness"] = Lamp.BRIGHTNESS
    if GATEWAY_ON:
        req.post(url=f"http://localhost:{ROUTER_PORT}/events", json=data)
    return data, 200


@app.route("/properties", methods=["GET"])
def getProperties():
    return {"properties" : ["on", "brightness"]}, 200

@app.route("/actions", methods=["GET"])
def getProperties():
    return {"actions" : ["toggle", "setBrightness"]}, 200

@app.route("/on", methods=["GET"])
def getOn():
    return {"on" : Lamp.ON}, 200

@app.route("/brightness", methods=["GET"])
def getBrightness():
    return {"brightness" : Lamp.BRIGHTNESS}, 200


if __name__ == "__main__":
    print("Initialisation...")
    print("Registering to the gateway")
    # response = req.post(url=f"http://localhost:{ROUTER_PORT}/thing", json=registration_body)
    # GATEWAY_ON = True
    app.run(port=PORT)