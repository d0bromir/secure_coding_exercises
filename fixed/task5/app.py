from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def encrypt(pt: bytes, aad=b''):
    key = get_random_bytes(32)
    cipher = AES.new(key, AES.MODE_GCM)
    cipher.update(aad)
    ct, tag = cipher.encrypt_and_digest(pt)
    return key, cipher.nonce, tag + ct

def decrypt(key, nonce, ct, aad=b''):
    tag = ct[:16]
    ciphertext = ct[16:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    cipher.update(aad)
    return cipher.decrypt_and_verify(ciphertext, tag)
