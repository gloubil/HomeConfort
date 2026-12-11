import connexion
from typing import Dict
from typing import Tuple
from typing import Union
import requests as req
from openapi_server.models.thing import Thing  # noqa: E501
from openapi_server.models.unregistered_thing import UnregisteredThing  # noqa: E501
from openapi_server import util

from openapi_server.controllers.rule_controller import RuleController
from openapi_server.rules.rule_1 import Rule1
from openapi_server.rules.rule_2 import Rule2

THING_LIST = []
EVENT_STREAM = []
next_id = 0

rule_controller = RuleController()
rule_controller.addRule(Rule1())
rule_controller.addRule(Rule2())


def events_post(body):  # noqa: E501
    """Trigger Event

    Trigger an event # noqa: E501

    :param body: 
    :type body: 

    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    model = body.get("model", None)

    if model == None:
        return {"error" : "No model in request"}

    request = {"things" : THING_LIST, "data" : body}

    rule_controller.run(request)

    EVENT_STREAM.append({"model" : model})

    return body


def events_stream_get():  # noqa: E501
    """Get Event Stream

    Get the event stream # noqa: E501


    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    return EVENT_STREAM, 200


def things_get():  # noqa: E501
    """List things

    List all things registered # noqa: E501


    :rtype: Union[List[Thing], Tuple[List[Thing], int], Tuple[List[Thing], int, Dict[str, str]]
    """
    return THING_LIST, 200

def things_id_actions_name_post(id_, name, body={}):  # noqa: E501
    """Action thing

    Push the action of a thing # noqa: E501

    :param id: id of the thing
    :type id: int
    :param name: name of the action
    :type name: str
    :param body: 
    :type body: 

    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    for thing in THING_LIST:
        if thing.get("id") == id_:
            baseUrl = thing.get("baseUrl")
            if body == None or body == {}:
                response = req.post(url=f"{baseUrl}/{name}")
            else:
                response = req.post(url=f"{baseUrl}/{name}", json=body)
            if not response:
                return {"error" : "action failed"}, 400
            return {"success" : True}, 200
    return {"error" : "Unknown Thing"}, 404
    
            



def things_id_automation_resume_post(id):  # noqa: E501
    """Resume Automation

    Resume the automation of a thing # noqa: E501

    :param id: id of the thing
    :type id: int

    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    return 'do some magic!'


def things_id_delete(id):  # noqa: E501
    """Delete thing

    Delete a thing # noqa: E501

    :param id: id of the thing
    :type id: int

    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    for i, thing in enumerate(THING_LIST):
        if thing.get("id") == id:
            THING_LIST.pop(i)
            return {"success" : True}, 200
    return {"error" : "thing not found"}, 404
    


def things_id_get(id_):  # noqa: E501
    """Thing Details

    Get details from a thing # noqa: E501

    :param id: id of the thing
    :type id: int

    :rtype: Union[Thing, Tuple[Thing, int], Tuple[Thing, int, Dict[str, str]]
    """
    for thing in THING_LIST:
        if thing.get("id") == id_:
            return thing, 200
    return {"error" : "thing not found"}, 404


def things_id_properties_get(id_):  # noqa: E501
    """Get all properties

    Get all the properties of a thing # noqa: E501

    :param id: id of the thing
    :type id: int

    :rtype: Union[List[object], Tuple[List[object], int], Tuple[List[object], int, Dict[str, str]]
    """
    thing, _ = things_id_get(id_)
    baseUrl = thing.get("baseUrl", None)
    if baseUrl == None:
        return {"error" : "thing not found"}, 404
    response = req.get(url=f"{baseUrl}/properties")
    if response:
        return response.json(), 200
    return {"error" : "thing not found"}, 404




def things_id_properties_name_get(id_, name):  # noqa: E501
    """Get thing property

    Get a single property of a thing # noqa: E501

    :param id: id of the thing
    :type id: int
    :param name: name of the property
    :type name: str

    :rtype: Union[object, Tuple[object, int], Tuple[object, int, Dict[str, str]]
    """
    thing, _ = things_id_get(id_)
    baseUrl = thing.get("baseUrl", None)
    if baseUrl == None:
        return {"error" : "thing not found"}, 404
    response = req.get(url=f"{baseUrl}/{name}")
    if response:
        return response.json(), 200
    return {"error" : "thing not found"}, 404
    


def things_post(unregistered_thing):  # noqa: E501
    """Thing Registration

    Register a thing # noqa: E501

    :param unregistered_thing: 
    :type unregistered_thing: dict | bytes

    :rtype: Union[Thing, Tuple[Thing, int], Tuple[Thing, int, Dict[str, str]]
    """
    global next_id
    thing = unregistered_thing
    thing["id"] = next_id
    next_id += 1
    THING_LIST.append(thing)
    return thing, 201