from thermostat import Thermostat
from flask import Flask, request
import requests as req
from time import sleep

app = Flask("thermostat")

success_message = {"success" : True}

ROUTER_PORT = 8080
PORT = 8081

registration_body = {
    "name" : "HomeThermos",
    "baseUrl" : f"http://localhost:{PORT}",
    "model" : "thermostat"
} 

# Actions
@app.route("/actions", methods=["GET"])
def get_actions():
    return {"actions" : ["setTarget", "setHeat", "setOff", "setEco"]}, 200

@app.route("/setTarget", methods=["POST"])
def setTarget(value):
    value = request.get_json().get("value")
    value = float(value)
    Thermostat.setTarget(value)
    return success_message, 200

@app.route("/setHeat", methods=["POST"])
def setHeat():
    Thermostat.setHeat()
    return success_message, 200

@app.route("/setOff", methods=["POST"])
def setOff():
    Thermostat.setOff()
    return success_message, 200

@app.route("/setEco", methods=["POST"])
def setEco():
    Thermostat.setEco()
    return success_message, 200

# Properties
@app.route("/temperature", methods=["GET"])
def get_properties():
    return {"properties" : ["temperature", "target", "mode"]}, 200

@app.route("/temperature", methods=["GET"])
def get_temperature():
    return {"temperature" : Thermostat.TEMPERATURE}, 200

@app.route("/target", methods=["GET"])
def get_target():
    return {"target" : Thermostat.TARGET}, 200

@app.route("/mode", methods=["GET"])
def get_mode():
    return {"mode" : Thermostat.MODE}, 200


@app.route("/simulate", methods=["POST"])
def simulate():
    Thermostat.simulate()
    data={"model" : "thermostat", "targetReached" : Thermostat.getTargetReached()}
    data["temperature"] = Thermostat.TEMPERATURE
    data["target"] = Thermostat.TARGET
    data["mode"] = Thermostat.MODE
    req.post(url=f"http://localhost:{ROUTER_PORT}/events", json=data)
    return data, 200

def run_no_gateway():
    print(f"TEMPERATURE : {Thermostat.TEMPERATURE:.2f}  TARGET : {Thermostat.TARGET}    MODE : {Thermostat.MODE}")
    target = input("NEW TARGET : ")
    if target == "":
        target = Thermostat.TARGET
    else:
        target = float(target)
    if target > Thermostat.TEMPERATURE:
        Thermostat.setHeat()
    else:
        Thermostat.setOff()
    Thermostat.setTarget(target)
    while not Thermostat.getTargetReached():
        sleep(0.5)
        Thermostat.simulate()
        print(f"TEMPERATURE : {Thermostat.TEMPERATURE:.2f}  TARGET : {Thermostat.TARGET}    MODE : {Thermostat.MODE}        ", end="\r")


if __name__ == "__main__":
    no_gateway_mode = False
    print("Initialisation...")
    print("Registering to the gateway")
    try:
        response = req.post(url=f"http://localhost:{ROUTER_PORT}/thing", json=registration_body)
        if response.status_code == 201:
            registration_body["id"] = response.json().get("id")
            print(f"Registering DONE !\n{registration_body}")
            app.run(port=PORT)
        else:
            print("REGISTRATION FAILED")
    except req.exceptions.ConnectionError as e:
        print("GATEWAY Connection Error")
        no_gateway_mode = True

    if no_gateway_mode:
        print("RUNNING WITHOUT GATEWAY")
        while True:
            try:
                run_no_gateway()
            except KeyboardInterrupt as e:
                print("\nSTOP")
                if str(input("Continuer (y/n) ? : ")) != "y":
                    break
    print("ENDING...")
    