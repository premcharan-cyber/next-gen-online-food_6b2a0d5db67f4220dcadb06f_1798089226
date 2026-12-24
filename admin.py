import uuid
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..storage import all_items, save_food, delete_food, update_order

bp = Blueprint("admin", __name__)
ALLOWED_STATUSES = {"placed","confirmed","preparing","out_for_delivery","delivered","cancelled"}

def require_admin():
    user = next((u for u in all_items("users") if u["id"] == get_jwt_identity()), None)
    return user and user.get("role") == "admin"

@bp.get("/orders")
@jwt_required()
def orders():
    if not require_admin(): return jsonify({"error":"Admin access required"}), 403
    return jsonify({"orders":all_items("orders")})

@bp.post("/foods")
@jwt_required()
def create_food():
    if not require_admin(): return jsonify({"error":"Admin access required"}), 403
    b = request.get_json(silent=True) or {}
    if not all(str(b.get(k,"")).strip() for k in ("name","restaurant","kitchen","description")):
        return jsonify({"error":"Missing required food fields"}), 400
    try: price = int(b.get("price",0))
    except (ValueError,TypeError): return jsonify({"error":"Price must be a whole number"}), 400
    if price <= 0: return jsonify({"error":"Price must be positive"}), 400
    food = {"id":str(uuid.uuid4()),"name":b["name"],"restaurant":b["restaurant"],
      "kitchen":b["kitchen"],"description":b["description"],"price":price,
      "image":b.get("image",""),"available":bool(b.get("available",True))}
    save_food(food)
    return jsonify({"food":food}), 201

@bp.delete("/foods/<food_id>")
@jwt_required()
def remove_food(food_id):
    if not require_admin(): return jsonify({"error":"Admin access required"}), 403
    delete_food(food_id)
    return jsonify({"message":"Food deleted"})

@bp.patch("/orders/<order_id>/status")
@jwt_required()
def status(order_id):
    if not require_admin(): return jsonify({"error":"Admin access required"}), 403
    new_status = (request.get_json(silent=True) or {}).get("status")
    if new_status not in ALLOWED_STATUSES: return jsonify({"error":"Invalid status"}), 400
    order = update_order(order_id,new_status)
    if not order: return jsonify({"error":"Order not found"}), 404
    return jsonify({"order":order})
