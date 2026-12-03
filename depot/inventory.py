from flask import Blueprint, abort, current_app, jsonify, request

from .db import get_db

bp = Blueprint("inventory", __name__)


@bp.get("/health")
def health():
    return {"status": "ok"}


@bp.get("/parts/<sku>")
def get_part(sku):
    row = get_db().execute("SELECT * FROM parts WHERE sku = ?", (sku,)).fetchone()
    if row is None:
        abort(404)
    return dict(row)


@bp.get("/parts/search")
def search_parts():
    q = request.args.get("q", "")
    rows = get_db().execute(
        "SELECT sku, name, qty, bin FROM parts WHERE name LIKE ? ORDER BY sku", (f"%{q}%",),
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@bp.get("/parts/low-stock")
def low_stock():
    limit = current_app.config["LOW_STOCK"]
    rows = get_db().execute(
        "SELECT sku, name, qty FROM parts WHERE qty <= ? ORDER BY qty", (limit,)
    ).fetchall()
    return jsonify([dict(r) for r in rows])
