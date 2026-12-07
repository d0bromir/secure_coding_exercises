from os import urandom

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(pt: bytes, aad=b""):
    key = AESGCM.generate_key(bit_length=256)
    nonce = urandom(12)
    ciphertext = AESGCM(key).encrypt(nonce, pt, aad)
    return key, nonce, ciphertext


def decrypt(key, nonce, ct, aad=b""):
    return AESGCM(key).decrypt(nonce, ct, aad)
