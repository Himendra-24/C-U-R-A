from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json or {}
    email = data.get('email')
    password = data.get('password')
    id_token = data.get('id_token')
    
    if not id_token and not (email and password):
        return jsonify({"error": "Credentials or token required"}), 400
        
    # TODO: Verify Firebase token if id_token is provided
    
    # Mock successful login
    return jsonify({
        "message": "Login successful",
        "user": {
            "uid": "mock-uid-123",
            "email": email or "admin@CURA.ai",
            "role": "admin",
            "hospital_name": "City General Hospital"
        },
        "token": "mock-jwt-token-abc-123"
    }), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    # Placeholder for hospital registration
    return jsonify({"message": "Registration successful"}), 201

