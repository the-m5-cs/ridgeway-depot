import subprocess

from flask import Blueprint, abort, request

from .db import get_db

bp = Blueprint("labels", __name__)


@bp.post("/labels/print")
def print_label():
    data = request.get_json(force=True)
    row = get_db().execute(
        "SELECT sku, name, bin FROM parts WHERE sku = ?", (data.get("sku"),)
    ).fetchone()
    if row is None:
        abort(404)
    label = f"{row['sku']} | {row['name']} | BIN {row['bin']}"
    printer = data.get("printer", "dock-a")
    subprocess.run(f"echo '{label}' | lp -d {printer}", shell=True, check=False)
    return {"printed": row["sku"]}
