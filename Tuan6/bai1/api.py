from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS  # Import thư viện CORS
from cipher.railfence import RailFenceCipher 

app = Flask(__name__)
CORS(app)  # Kích hoạt CORS để UI gọi được API

# Khởi tạo đối tượng Rail Fence
railfence_cipher = RailFenceCipher()

# Route trang chủ: giúp hiển thị file UI trực tiếp từ server
@app.route('/')
def home():
    # Giả sử file railfence.html nằm cùng cấp với api.py
    return send_from_directory('.', 'railfence.html')

@app.route('/api/railfence/encrypt', methods=['POST'])
def encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = int(str(data['key']).strip())
    encrypted_text = railfence_cipher.rail_fence_encrypt(plain_text, key)
    return jsonify({'encrypted_text': encrypted_text})

@app.route('/api/railfence/decrypt', methods=['POST'])
def decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = int(str(data['key']).strip())
    decrypted_text = railfence_cipher.rail_fence_decrypt(cipher_text, key)
    return jsonify({'decrypted_text': decrypted_text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)