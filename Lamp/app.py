from Lamp import Lamp
from flask import Flask, request
import requests as req
import threading

app = Flask("lamp")

success_message = {"success" : True}

ROUTER_PORT = 8080
PORT = 8082
GATEWAY_ON = False


registration_body = {
    "name" : "HomeLamp",
    "baseUrl" : f"http://127.0.0.1:{PORT}",
    "model" : "lamp"
} 


@app.route("/on", methods=["POST"])
def setOn():
    Lamp.toggle("ON")
    return success_message, 200

@app.route("/off", methods=["POST"])
def setOff():
    Lamp.toggle("OFF")
    return success_message, 200

@app.route("/setBrightness", methods=["POST"])
def setBrightness():
    val = request.get_json().get("brightness")
    Lamp.setBrightness(val)
    return success_message, 200

def send_event(data):
    req.post(url=f"http://127.0.0.1:{ROUTER_PORT}/events", json=data)

@app.route("/simulate", methods=["POST"])
def simulate():
    global GATEWAY_ON
    data={"model" : "lamp"}
    data["on"] = Lamp.ON
    data["brightness"] = Lamp.BRIGHTNESS
    if GATEWAY_ON:
        thread = threading.Thread(target=send_event, args=(data,), daemon=True)
        thread.start()
    return data, 200


@app.route("/properties", methods=["GET"])
def getProperties():
    return {"properties" : ["mode", "brightness"]}, 200

@app.route("/actions", methods=["GET"])
def getActions():
    return {"actions" : [
        {"name" : "on", "type" : "push"},
        {"name" : "off", "type" : "push"},
        {"name" : "setBrightness", "type" : "number", "attribute" : "brightness"},

    ]}, 200

@app.route("/mode", methods=["GET"])
def getMode():
    return {"mode" : Lamp.MODE}, 200

@app.route("/brightness", methods=["GET"])
def getBrightness():
    return {"brightness" : Lamp.BRIGHTNESS}, 200


if __name__ == "__main__":
    print("Initialisation...")
    print("Registering to the gateway")
    try:
        response = req.post(url=f"http://localhost:{ROUTER_PORT}/things", json=registration_body)
        thing = response.json()
        print(f"REGISTERED AS A THING WITH ID : {thing.get("id")}")
        GATEWAY_ON = True
    except:
        print("WORKING WITHOUT GATEWAY")
    app.run(port=PORT)