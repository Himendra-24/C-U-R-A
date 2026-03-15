from flask import Blueprint, request, jsonify
from database.mongodb_connection import get_db

driver_bp = Blueprint('driver', __name__)

@driver_bp.route('/drivers', methods=['GET'])
def get_drivers():
    db = get_db()
    if db is None: return jsonify({"error": "DB not initialized"}), 500
    try:
        cursor = db.drivers.find()
        drivers = []
        for d in cursor:
            d['_id'] = str(d['_id'])
            drivers.append(d)
        return jsonify(drivers), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

