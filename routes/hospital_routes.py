from flask import Blueprint, request, jsonify
from database.mongodb_connection import get_db

hospital_bp = Blueprint('hospital', __name__)

@hospital_bp.route('/hospitals', methods=['GET'])
def get_hospitals():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        cursor = db.hospitals.find()
        hospitals = []
        for h in cursor:
            h['_id'] = str(h['_id'])
            hospitals.append(h)
        return jsonify(hospitals), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

