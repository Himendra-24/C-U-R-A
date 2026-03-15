from flask import Blueprint, request, jsonify
from database.mongodb_connection import get_db
from bson import ObjectId
import datetime

patient_bp = Blueprint('patient', __name__)

@patient_bp.route('/patients', methods=['GET'])
def get_patients():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        patients_cursor = db.patients.find()
        patients = []
        for p in patients_cursor:
            p['_id'] = str(p['_id'])
            patients.append(p)
        return jsonify(patients), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@patient_bp.route('/patients', methods=['POST'])
def create_patient():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    data = request.json
    
    if not data or 'first_name' not in data:
        return jsonify({"error": "Missing patient data: first_name required"}), 400
        
    patient_doc = {
        "patient_id": data.get("id", f"RE-{datetime.datetime.now().strftime('%M%S')}"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "dob": data.get("dob"),
        "gender": data.get("gender"),
        "blood_type": data.get("blood_type"),
        "allergies": data.get("allergies", []),
        "chronic_conditions": data.get("chronic_conditions", []),
        "current_medications": data.get("current_medications", []),
        "emergency_contact": data.get("emergency_contact", {}),
        "created_at": datetime.datetime.utcnow().isoformat()
    }
    
    try:
        result = db.patients.insert_one(patient_doc)
        patient_doc['_id'] = str(result.inserted_id)
        return jsonify({"message": "Patient created", "patient": patient_doc}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@patient_bp.route('/patients/<id>', methods=['GET'])
def get_patient(id):
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        patient = db.patients.find_one({"patient_id": id})
        if not patient:
            try:
                patient = db.patients.find_one({"_id": ObjectId(id)})
            except:
                pass
        
        if patient:
            patient['_id'] = str(patient['_id'])
            return jsonify(patient), 200
        return jsonify({"error": "Patient not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

