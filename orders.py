import uuid
from datetime import datetime, timezone
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..storage import all_items, get_food, add_order

bp = Blueprint("orders", __name__)

@bp.post("")
@jwt_required()
def create_order():
    body = request.get_json(silent=True) or {}
    items = body.get("items", [])
    address = body.get("delivery_address","").strip()
    if not items or not address: return jsonify({"error":"Items and delivery address are required"}), 400
    normalized, total = [], 0
    for item in items:
        food = get_food(str(item.get("food_id","")))
        qty = item.get("quantity")
        if not food or not isinstance(qty,int) or qty < 1 or qty > 50:
            return jsonify({"error":"Invalid food item or quantity"}), 400
        normalized.append({"food_id":food["id"],"name":food["name"],"quantity":qty,"unit_price":food["price"]})
        total += food["price"] * qty
    order = {"id":str(uuid.uuid4()),"user_id":get_jwt_identity(),"items":normalized,
             "delivery_address":address,"total":total,"status":"placed",
             "payment_method":body.get("payment_method","cash_on_delivery"),
             "created_at":datetime.now(timezone.utc).isoformat()}
    add_order(order)
    return jsonify({"order":order}), 201

@bp.get("/mine")
@jwt_required()
def my_orders():
    orders = [o for o in all_items("orders") if o["user_id"] == get_jwt_identity()]
    return jsonify({"orders":orders})
