from flask import Flask, request, jsonify
import random

app = Flask(__name__)

# Real vaxtda onlayn yaddaş (Məlumat bazası)
users_database = {
    "0509681231": {"name": "Admin Heydər", "banned": False, "role": "admin", "money": 500000},
    "0501112233": {"name": "Əli", "banned": False, "role": "user", "money": 150000}
}

countries_database = {
    "Alpaniya": {
        "owner": "0501112233", "gov": "Kiber-Monarxiya", "money": 50000, 
        "soldiers": 1200, "banks": 1, "companies": 3, "status": "Sülh",
        "population": 500000, "tax_rate": 10
    }
}

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    phone = data.get("phone", "").replace(" ", "")
    
    if phone == "0509681231":
        return jsonify({"status": "success", "role": "admin", "name": "Admin Heydər", "msg": "Admin Girişi!"})
        
    if phone not in users_database:
        # Yeni oyunçunu avtomatik qeydiyyat edirik
        users_database[phone] = {"name": f"Oyunçu_{phone[-4:]}", "banned": False, "role": "user", "money": 100000}
        
    user = users_database[phone]
    if user["banned"]:
        return jsonify({"status": "error", "msg": "🛑 BAN OLUNMUSUNUZ!"})
        
    return jsonify({"status": "success", "role": "user", "name": user["name"], "money": user["money"]})

@app.route('/get_world', methods=['GET'])
def get_world():
    return jsonify({"countries": countries_database, "users": users_database})

@app.route('/create_country', methods=['POST'])
def create_country():
    data = request.json
    phone = data.get("phone")
    c_name = data.get("c_name")
    
    if c_name in countries_database:
        return jsonify({"status": "error", "msg": "Bu adda dövlət artıq var!"})
        
    countries_database[c_name] = {
        "owner": phone, "gov": "Rəqəmsal Respublika", "money": 20000,
        "soldiers": 200, "banks": 0, "companies": 1, "status": "Sülh",
        "population": 100000, "tax_rate": 10
    }
    return jsonify({"status": "success", "msg": f"{c_name} dövləti uğurla quruldu!"})

@app.route('/sell_country', methods=['POST'])
def sell_country():
    data = request.json
    c_name = data.get("c_name")
    price = data.get("price")
    
    if c_name in countries_database:
        countries_database[c_name]["status"] = f"Satılır: {price} e-AZN"
        return jsonify({"status": "success", "msg": "Dövlət qlobal bazara çıxarıldı!"})
    return jsonify({"status": "error", "msg": "Dövlət tapılmadı."})

@app.route('/buy_country', methods=['POST'])
def buy_country():
    data = request.json
    phone = data.get("phone")
    c_name = data.get("c_name")
    
    if c_name not in countries_database or "Satılır" not in countries_database[c_name]["status"]:
        return jsonify({"status": "error", "msg": "Dövlət satışda deyil!"})
        
    c_data = countries_database[c_name]
    price = int(c_data["status"].split(":")[1].split()[0])
    old_owner = c_data["owner"]
    
    if users_database[phone]["money"] >= price:
        users_database[phone]["money"] -= price
        users_database[old_owner]["money"] += price
        c_data["owner"] = phone
        c_data["status"] = "Sülh"
        return jsonify({"status": "success", "msg": "Alqı-satqı uğurla tamamlandı!"})
    return jsonify({"status": "error", "msg": "Kifayət qədər pulunuz yoxdur!"})

if __name__ == '__main__':
    # Serveri qlobal internetə açmaq üçün host='0.0.0.0' yazırıq
    app.run(host='0.0.0.0', port=5000, debug=True)

