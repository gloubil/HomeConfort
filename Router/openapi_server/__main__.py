#!/usr/bin/env python3

import connexion

from openapi_server import encoder
from openapi_server.interface.interface_app import app_int, fast_fix_app


def main():
    app = connexion.App(__name__, specification_dir='./openapi/')
    app.app.json_encoder = encoder.JSONEncoder
    app.add_api('openapi.yaml',
                arguments={'title': 'Router'},
                pythonic_params=True)
                
    # Adding Dashboard
    app.app.register_blueprint(app_int, url_prefix="/dashboard")

    # Fast fixes Blueprint
    app.app.register_blueprint(fast_fix_app, url_prefix="/")

    app.run(port=8080)


if __name__ == '__main__':
    main()
