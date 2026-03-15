from flask import Blueprint, request, jsonify
from database.mongodb_connection import get_db
import datetime

emergency_bp = Blueprint('emergency', __name__)

@emergency_bp.route('/sos', methods=['POST'])
def trigger_sos():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    data = request.json
    
    if not data or 'patient_id' not in data:
         return jsonify({"error": "Missing required data: patient_id"}), 400
         
    emergency_doc = {
        "case_id": f"EMS-{datetime.datetime.now().strftime('%H%M%S')}",
        "patient_id": data.get("patient_id"),
        "type": data.get("type", "Medical Emergency"),
        "severity": data.get("severity", "critical"),
        "location": data.get("location", {"lat": 0, "lng": 0}),
        "status": "pending_dispatch",
        "workflow": [
            {
                "step": "sos_received",
                "time": datetime.datetime.utcnow().isoformat(),
                "description": "SOS trigger received by AI system"
            }
        ],
        "created_at": datetime.datetime.utcnow().isoformat()
    }
    
    try:
        result = db.emergencies.insert_one(emergency_doc)
        emergency_doc['_id'] = str(result.inserted_id)
        
        # Real-time event can be emitted here later by importing socketio
        
        return jsonify({"message": "Emergency triggered", "data": emergency_doc}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@emergency_bp.route('/emergencies', methods=['GET'])
def get_emergencies():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        cursor = db.emergencies.find().sort("created_at", -1)
        emergencies = []
        for e in cursor:
            e['_id'] = str(e['_id'])
            emergencies.append(e)
        return jsonify(emergencies), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@emergency_bp.route('/emergency/<case_id>/status', methods=['PUT'])
def update_status(case_id):
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    data = request.json
    new_status = data.get('status')
    
    if not new_status:
        return jsonify({"error": "No status provided"}), 400
        
    try:
        update_result = db.emergencies.update_one(
            {"case_id": case_id},
            {
                "$set": {"status": new_status},
                "$push": {
                    "workflow": {
                        "step": new_status,
                        "time": datetime.datetime.utcnow().isoformat()
                    }
                }
            }
        )
        if update_result.modified_count > 0:
            return jsonify({"message": f"Status updated to {new_status}"}), 200
        return jsonify({"error": "Emergency not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

