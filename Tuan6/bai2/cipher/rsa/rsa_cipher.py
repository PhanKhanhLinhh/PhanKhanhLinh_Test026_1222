import os
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
from Crypto.Hash import SHA256
from Crypto.Signature import pkcs1_15

class RSACipher:
    def __init__(self):
        # Đường dẫn lưu khóa mặc định
        self.private_key_path = "cipher/rsa/keys/private.pem"
        self.public_key_path = "cipher/rsa/keys/public.pem"

    def generate_keys(self):
        """Khởi tạo cặp khóa công khai và bí mật"""
        key = RSA.generate(2048)
        private_key = key.export_key()
        public_key = key.public_key().export_key()
        
        # Tạo thư mục lưu khóa nếu chưa có
        os.makedirs("cipher/rsa/keys", exist_ok=True)

        with open(self.private_key_path, "wb") as f:
            f.write(private_key)
        with open(self.public_key_path, "wb") as f:
            f.write(public_key)
        return "Keys generated and saved successfully!"

    def load_keys(self):
        """Đọc file .pem và trả về cặp đối tượng khóa cho file api.py sử dụng"""
        if not os.path.exists(self.private_key_path) or not os.path.exists(self.public_key_path):
            self.generate_keys()

        with open(self.private_key_path, "rb") as f:
            private_key = RSA.import_key(f.read())
        with open(self.public_key_path, "rb") as f:
            public_key = RSA.import_key(f.read())
        return private_key, public_key

    def encrypt(self, message: str, key) -> bytes:
        """Mã hóa văn bản bằng đối tượng key được truyền từ api.py"""
        cipher = PKCS1_v1_5.new(key)
        ciphertext = cipher.encrypt(message.encode('utf-8'))
        return ciphertext  # Trả về bytes để api.py xử lý .hex()

    def decrypt(self, ciphertext: bytes, key) -> str:
        """Giải mã văn bản bằng đối tượng key được truyền từ api.py"""
        cipher = PKCS1_v1_5.new(key)
        decrypted_message = cipher.decrypt(ciphertext, None)
        if decrypted_message is None:
            return "Decryption failed"
        return decrypted_message.decode('utf-8')

    def sign(self, message: str, private_key) -> bytes:
        """Tạo chữ ký điện tử bằng đối tượng private_key từ api.py"""
        h = SHA256.new(message.encode('utf-8'))
        signature = pkcs1_15.new(private_key).sign(h)
        return signature  # Trả về bytes để api.py xử lý .hex()

    def verify(self, message: str, signature: bytes, public_key) -> bool:
        """Kiểm tra chữ ký điện tử bằng đối tượng public_key từ api.py"""
        h = SHA256.new(message.encode('utf-8'))
        try:
            pkcs1_15.new(public_key).verify(h, signature)
            return True
        except (ValueError, TypeError):
            return False