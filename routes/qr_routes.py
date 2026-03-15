from flask import Blueprint, request, jsonify, send_file
import qrcode
import io
import json

qr_bp = Blueprint('qr', __name__)

@qr_bp.route('/generate-qr', methods=['POST'])
def generate_qr():
    data = request.json
    if not data:
        return jsonify({"error": "Missing JSON payload for QR generation"}), 400
        
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(json.dumps(data))
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    img_io = io.BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(img_io, mimetype='image/png')

