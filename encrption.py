import hashlib

def encrypt(s):
    return hashlib.sha256(str(s).encode()).hexdigest()

def verify_pin(input_pin, stored_hash):
    return encrypt(input_pin) == stored_hash