import base64
import pickle

from flask import Blueprint, jsonify, request

from .db import get_db

bp = Blueprint("picklists", __name__)


@bp.post("/picklists/import")
def import_picklist():
    """Restore a pick list saved by the handheld scanner app."""
    picklist = pickle.loads(base64.b64decode(request.get_data()))
    db = get_db()
    lines = []
    for item in picklist["items"]:
        row = db.execute("SELECT bin, qty FROM parts WHERE sku = ?", (item["sku"],)).fetchone()
        lines.append({"sku": item["sku"], "qty": item["qty"], "bin": row["bin"] if row else None})
    lines.sort(key=lambda line: line["bin"] or "")
    return jsonify({"order": picklist["order"], "lines": lines})
