"""A small web front end for RoomBook (Flask). Provided as a starting point.

Run locally:   flask --app roombook.app run --port 8000
Run in Docker: see the README.
"""

import os

from flask import Flask, jsonify

from roombook import service
from roombook.store import Store


def create_app(db_path=None):
    app = Flask(__name__)
    # Sprint 3 changes how the secret key is set. Leave this line until then.
    app.config["SECRET_KEY"] = os.environ.get("ROOMBOOK_SECRET_KEY", "dev-only-change-me")
    store = Store(db_path or os.environ.get("ROOMBOOK_DB", ":memory:"))

    @app.get("/health")
    def health():
        return jsonify(status="ok", rooms=store.count_rooms())

    @app.get("/rooms")
    def rooms():
        try:
            return jsonify(service.list_rooms(store))
        except NotImplementedError:
            return jsonify(error="list_rooms isn't built yet (Sprint 0)"), 501

    return app


app = create_app() if os.environ.get("ROOMBOOK_AUTOSTART") else None
