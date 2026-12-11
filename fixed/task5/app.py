import os
from Crypto.Cipher import AES

K = b'0123456789abcdef'


def encrypt(pt: bytes, aad=b''):
    nonce = os.urandom(12)
    cipher = AES.new(K, AES.MODE_GCM, nonce=nonce)

    if aad:
        cipher.update(aad)

    ciphertext, tag = cipher.encrypt_and_digest(pt)

    # Append the authentication tag to the ciphertext.
    return K, nonce, ciphertext + tag


def decrypt(key, nonce, ct, aad=b''):
    # Last 16 bytes contain the authentication tag.
    ciphertext = ct[:-16]
    tag = ct[-16:]

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    if aad:
        cipher.update(aad)

    return cipher.decrypt_and_verify(ciphertext, tag)
