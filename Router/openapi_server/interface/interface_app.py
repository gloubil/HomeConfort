from flask import Blueprint, render_template, request
import os
from openapi_server.controllers.default_controller import THING_LIST

app_int = Blueprint("dashboard", __name__, template_folder=os.path.join(os.path.dirname(__file__), "templates"))

@app_int.route("/")
def accueil():
    return render_template("main_page.html", things=THING_LIST)