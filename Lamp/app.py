from Lamp import Lamp
from flask import Flask, request
import requests as req

app = Flask("lamp")

success_message = {"success" : True}

ROUTER_PORT = 8080
PORT = 8082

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
    data={"model" : "lamp"}
    data["on"] = Lamp.ON
    data["brightness"] = Lamp.BRIGHTNESS
    # req.post(url=f"http://localhost:{ROUTER_PORT}/events", json=data)
    return data 

if __name__ == "__main__":
    print("Initialisation...")
    print("Registering to the gateway")
    # response = req.post(url=f"http://localhost:{ROUTER_PORT}/thing", json=registration_body)
    app.run(port=PORT)