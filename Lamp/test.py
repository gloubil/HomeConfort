import requests as req

# Toggle ON
# Toggle OFF
# Brightness

ENDPOINT = "http://localhost:8082"

def get_api_mode():
    global ENDPOINT
    response = req.get(url=f"{ENDPOINT}/mode")
    return response.json().get("mode")


def get_api_brightness():
    global ENDPOINT
    response = req.get(url=f"{ENDPOINT}/brightness")
    return response.json().get("brightness")





print("====== BEGIN LAMP TESTS ======")

req.post(url=f"{ENDPOINT}/on")
assert get_api_mode() == "ON"

req.post(url=f"{ENDPOINT}/off")
assert get_api_mode() == "OFF"

req.post(url=f"{ENDPOINT}/setBrightness", json={"brightness" : 70})
assert get_api_brightness() == 70

print("====== LAMP TESTS OK ======")