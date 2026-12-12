from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad
from Crypto.Random import get_random_bytes

K=b'0123456789abcdef'

def encrypt(pt:bytes,aad=b''):
    key = get_random_bytes(16)
    cipher = AES.new(key,AES.MODE_GCM)
    cipher.update(aad)
    ct, tag = cipher.encrypt_and_digest(pt)
    return key, cipher.nonce, ct + tag

def decrypt(key,nonce,ct,aad=b''):
    cipher = AES.new(key,AES.MODE_GCM,nonce=nonce)
    cipher.update(aad)
    return cipher.decrypt_and_verify(ct[:-16],ct[-16:])