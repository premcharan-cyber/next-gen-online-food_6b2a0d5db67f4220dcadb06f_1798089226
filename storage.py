import json, os, threading
from pathlib import Path
from werkzeug.security import generate_password_hash

_lock = threading.RLock()
BASE = Path(__file__).resolve().parent.parent
DATA_PATH = Path(os.getenv("DATA_FILE", str(BASE / "instance" / "data.json")))
if not DATA_PATH.is_absolute():
    DATA_PATH = BASE / DATA_PATH

SEED = {
 "users": [],
 "foods": [
  {"id":"food-1001","name":"Hyderabadi Chicken Biryani","restaurant":"Nawab's Kitchen","kitchen":"Tandoor","description":"Aromatic basmati rice, spices and tender chicken.","price":249,"image":"https://images.unsplash.com/photo-1563379091339-03246963d96c?w=900","available":True},
  {"id":"food-1002","name":"Paneer Tikka","restaurant":"Spice Route Grill","kitchen":"Tandoor","description":"Char-grilled paneer with a smoky marinade.","price":189,"image":"https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=900","available":True},
  {"id":"food-1003","name":"Masala Dosa","restaurant":"Coastal Cafe","kitchen":"Coast","description":"Crisp dosa with potato masala and chutneys.","price":129,"image":"https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=900","available":True},
  {"id":"food-1004","name":"Gulab Jamun","restaurant":"Sweet Route","kitchen":"Sweet Route","description":"Soft milk dumplings in cardamom syrup.","price":99,"image":"https://images.unsplash.com/photo-1666190092159-3c7b0e6a6b1b?w=900","available":True}
 ],
 "orders": []
}

def _read():
    if not DATA_PATH.exists():
        return json.loads(json.dumps(SEED))
    return json.loads(DATA_PATH.read_text())

def _write(data):
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = DATA_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(DATA_PATH)

def init_storage():
    with _lock:
        if not DATA_PATH.exists():
            data = json.loads(json.dumps(SEED))
            admin_email = os.getenv("ADMIN_EMAIL", "admin@spiceroute.local").lower()
            admin_password = os.getenv("ADMIN_PASSWORD", "ChangeThisAdminPassword123!")
            data["users"].append({"id":"user-admin","name":"Administrator","email":admin_email,
                "password_hash":generate_password_hash(admin_password),"role":"admin"})
            _write(data)

def all_items(collection):
    with _lock: return _read().get(collection, [])

def get_user_by_email(email):
    return next((u for u in all_items("users") if u["email"] == email.lower()), None)

def add_user(user):
    with _lock:
        data = _read(); data["users"].append(user); _write(data)

def get_food(food_id):
    return next((f for f in all_items("foods") if f["id"] == food_id), None)

def save_food(food):
    with _lock:
        data = _read()
        for i, old in enumerate(data["foods"]):
            if old["id"] == food["id"]:
                data["foods"][i] = food; break
        else: data["foods"].append(food)
        _write(data)

def delete_food(food_id):
    with _lock:
        data = _read()
        data["foods"] = [f for f in data["foods"] if f["id"] != food_id]
        _write(data)

def add_order(order):
    with _lock:
        data = _read(); data["orders"].append(order); _write(data)

def update_order(order_id, status):
    with _lock:
        data = _read()
        for order in data["orders"]:
            if order["id"] == order_id:
                order["status"] = status; _write(data); return order
    return None
