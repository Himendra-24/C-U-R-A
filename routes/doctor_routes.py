from flask import Blueprint, request, jsonify
from database.mongodb_connection import get_db

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/doctors', methods=['GET'])
def get_doctors():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        cursor = db.doctors.find()
        doctors = []
        for d in cursor:
            d['_id'] = str(d['_id'])
            doctors.append(d)
        return jsonify(doctors), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@doctor_bp.route('/doctors', methods=['POST'])
def add_doctor():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    data = request.json
    
    if not data or 'name' not in data:
        return jsonify({"error": "Missing doctor name"}), 400
        
    doc = {
        "name": data.get("name"),
        "specialization": data.get("specialization"),
        "department": data.get("department"),
        "status": data.get("status", "Available"),
        "contact": data.get("contact"),
        "hospital_id": data.get("hospital_id", "H01")
    }
    
    try:
        result = db.doctors.insert_one(doc)
        doc['_id'] = str(result.inserted_id)
        return jsonify({"message": "Doctor added", "data": doc}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

