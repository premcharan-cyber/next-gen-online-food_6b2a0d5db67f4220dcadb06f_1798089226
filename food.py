from flask import Blueprint, request, jsonify
from ..storage import all_items

bp = Blueprint("food", __name__)

@bp.get("/foods")
def foods():
    items = [f for f in all_items("foods") if f.get("available", True)]
    kitchen = request.args.get("kitchen")
    search = request.args.get("q","").lower()
    if kitchen: items = [f for f in items if f.get("kitchen","").lower() == kitchen.lower()]
    if search: items = [f for f in items if search in (f["name"]+" "+f["description"]+" "+f["restaurant"]).lower()]
    return jsonify({"foods":items})

@bp.get("/kitchens")
def kitchens():
    return jsonify({"kitchens":sorted({f.get("kitchen","Other") for f in all_items("foods")})})
