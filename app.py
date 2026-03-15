from flask import Flask, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO
from config import Config
from database.mongodb_connection import init_db

# Initialize SocketIO globally
socketio = SocketIO(cors_allowed_origins="*")

def create_app():
    # Initialize Flask App
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS
    CORS(app)

    # Initialize Database
    init_db(app)

    # Attach SocketIO to app
    socketio.init_app(app)

    # Register Blueprints (Routes)
    from routes.auth_routes import auth_bp
    from routes.patient_routes import patient_bp
    from routes.emergency_routes import emergency_bp
    from routes.doctor_routes import doctor_bp
    from routes.hospital_routes import hospital_bp
    from routes.driver_routes import driver_bp
    from routes.qr_routes import qr_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(patient_bp, url_prefix='/api')
    app.register_blueprint(emergency_bp, url_prefix='/api')
    app.register_blueprint(doctor_bp, url_prefix='/api')
    app.register_blueprint(hospital_bp, url_prefix='/api')
    app.register_blueprint(driver_bp, url_prefix='/api')
    app.register_blueprint(qr_bp, url_prefix='/api')

    @app.route('/', methods=['GET'])
    def health_check():
        return jsonify({
            "status": "healthy", 
            "service": "CURA Backend API",
            "version": "1.0.0"
        }), 200

    return app

# Initialize the app instance
app = create_app()

# SocketIO Events
@socketio.on('connect')
def handle_connect():
    print('Client connected to real-time server')

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('driver_location')
def handle_location(data):
    # Broadcast driver location update to all connected dashboard clients
    socketio.emit('ambulance_update', data, broadcast=True)

@socketio.on('status_change')
def handle_status(data):
    # Broadcast emergency status changes
    socketio.emit('emergency_status', data, broadcast=True)

if __name__ == '__main__':
    # Start the application
    print("Starting CURA Backend Server...")
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)

