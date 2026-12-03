from pathlib import Path

import yaml
from flask import Flask

from . import db, inventory, labels, picklists

ROOT = Path(__file__).resolve().parent.parent


def create_app(database=None):
    app = Flask(__name__)
    with open(ROOT / "config.yaml", encoding="utf-8") as fh:
        settings = yaml.safe_load(fh)
    app.config["PRINTERS"] = settings["printers"]
    app.config["LOW_STOCK"] = settings["low_stock_threshold"]
    app.config["DATABASE"] = database or str(ROOT / "depot.sqlite3")
    db.init_db(app.config["DATABASE"])
    app.register_blueprint(inventory.bp)
    app.register_blueprint(labels.bp)
    app.register_blueprint(picklists.bp)
    return app
