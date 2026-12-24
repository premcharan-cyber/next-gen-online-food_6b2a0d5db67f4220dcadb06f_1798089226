import uuid
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from ..storage import get_user_by_email, add_user, all_items

bp = Blueprint("auth", __name__)

def public_user(u):
    return {"id":u["id"],"name":u["name"],"email":u["email"],"role":u["role"]}

@bp.post("/register")
def register():
    body = request.get_json(silent=True) or {}
    name, email, password = (body.get(k, "").strip() for k in ("name","email","password"))
    if not name or not email or len(password) < 8:
        return jsonify({"error":"Name, valid email and password (at least 8 characters) are required"}), 400
    if get_user_by_email(email):
        return jsonify({"error":"Email is already registered"}), 409
    user = {"id":str(uuid.uuid4()),"name":name,"email":email.lower(),
            "password_hash":generate_password_hash(password),"role":"customer"}
    add_user(user)
    token = create_access_token(identity=user["id"])
    return jsonify({"access_token":token,"user":public_user(user)}), 201

@bp.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    user = get_user_by_email(body.get("email","").strip())
    if not user or not check_password_hash(user["password_hash"], body.get("password","")):
        return jsonify({"error":"Invalid email or password"}), 401
    return jsonify({"access_token":create_access_token(identity=user["id"]),"user":public_user(user)})

@bp.get("/me")
@jwt_required()
def me():
    uid = get_jwt_identity()
    user = next((u for u in all_items("users") if u["id"] == uid), None)
    if not user: return jsonify({"error":"User not found"}), 404
    return jsonify({"user":public_user(user)})
