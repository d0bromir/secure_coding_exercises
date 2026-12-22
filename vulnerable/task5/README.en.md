```
Task 5 — Cryptography: ECB vs. AEAD (AES-GCM)
Idea: Demonstrate the weakness of ECB (repeated blocks) versus authenticated encryption (GCM).
Vulnerability: AES.MODE_ECB without authentication leaks patterns/structure and may allow manipulation.
Solution: AES-GCM (or ChaCha20-Poly1305) with a nonce, key management, and optional AAD.
Acceptance criteria:
    • In vulnerable, ciphertext blocks 0..16 and 16..32 are identical for repeated input.
    • In fixed, encryption and decryption restore the plaintext; there is no “pattern leak.”
Common pitfalls:
    • Random nonces/keys, but reusing a nonce with the same key is dangerous.
    • Confusing the pycryptodome and cryptography APIs.
Hints:
    • Hint 1: “What does ECB do visually to data with repeated blocks?”
    • Hint 2: “What does ‘AEAD’ add compared with encryption alone?”
    • Hint 3: “How is the nonce managed in GCM?”
Extension: Add AAD and demonstrate failure when it is changed.
```
