from flask import Blueprint, render_template, request
import os
from openapi_server.controllers.default_controller import THING_LIST
import requests as req

app_int = Blueprint(
    "dashboard",
    __name__,
    template_folder=os.path.join(os.path.dirname(__file__), "templates"),
    static_folder=os.path.join(os.path.dirname(__file__), "static")

)

fast_fix_app = Blueprint("fast_fix", __name__)

@app_int.route("/")
def accueil():
    return render_template("main_page.html", things=THING_LIST)

@fast_fix_app.route("/things/<int:id>/actions")
def get_thing_actions(id):
    for thing in THING_LIST:
        if thing["id"] == int(id):
            response = req.get(url=f"{thing["baseUrl"]}/actions")
            return response.json()