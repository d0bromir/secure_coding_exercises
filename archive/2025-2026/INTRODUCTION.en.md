> 📦 **Archive.** This is the 2025/2026 academic-year edition of the introduction, preserved without changes to its content.
> The current edition (2026/2027) is in [INTRODUCTION.md](../../INTRODUCTION.en.md).

# 🎓 Introduction to Secure Code Programming (Secure Coding)

> Prepared for the course **“Secure Coding”**
> Burgas State University, Prof. Dr. Asen Zlatarov
> © 2025 — For academic use with attribution

---

## 📖 Introduction

Secure coding is a discipline that brings together **engineering practices, information security, and architectural thinking**.
Its goal is simple—**code should remain protected even when it is attacked**.

Every programmer today is also a potential “guardian” of information security.
The code we write can protect or endanger an entire organization.

---

## 🧩 Part I — Modern context and motivation

### 1. The need for secure systems

* Over the past decade, **90% of vulnerabilities** have originated from coding or configuration errors.
* Dependencies and open source increase risk—malicious packages, supply-chain attacks, and compromised CI/CD environments are becoming more common.
* Some of the best-known breaches (Equifax, SolarWinds, Log4Shell) began with small oversights in code.

**Key rule:**

> Security is a quality, not an add-on. If code is not secure, it is not “good code.”

---

### 2. A proactive development process

Modern approaches replace the “we'll do a security test at the end” model with **integrated security throughout the lifecycle** (Secure SDLC).

Stages of the secure lifecycle:

1. **Planning** — define security requirements.
2. **Design** — model threats and choose appropriate protections.
3. **Implementation** — use secure libraries and APIs.
4. **Testing** — perform SAST, DAST, fuzzing, and code reviews.
5. **Maintenance** — update dependencies and manage vulnerabilities.

**DevSecOps** is the practical implementation:

> “Security is everyone’s responsibility.”
> Every push goes through automated security checks.

---

### 3. Secure design principles

| Principle             | Explanation                                                   |
| --------------------- | ------------------------------------------------------------- |
| **Least Privilege**   | Grant the minimum permissions possible.                       |
| **Defense in Depth**  | Protect at multiple layers—code, infrastructure, access.      |
| **Fail Securely**     | On error, the system must remain secure.                       |
| **Secure by Default** | Default settings are safe.                                    |
| **Open Design**       | No “secrets” in the algorithm—only the keys are secret.        |
| **Zero Trust**        | Verify every interaction—even between internal components.    |
| **Auditability**      | Record all important actions so they can be traced.            |

---

### 4. Threat Modeling

**Goal:** identify vulnerabilities before they are exploited.

**Process (Microsoft STRIDE):**

* **S**poofing — impersonating an identity;
* **T**ampering — modifying data;
* **R**epudiation — inability to prove an action occurred;
* **I**nformation Disclosure — data leakage;
* **D**enial of Service — service disruption;
* **E**levation of Privilege — gaining unauthorized permissions.

Output: a data flow diagram (DFD) with potential threats and controls.

---

## ⚙️ Part II — Secure coding techniques

### 5. Sandboxing and isolation

A **sandbox** is a protected environment that isolates code from the system:

* **iOS and Android**: each application runs under its own UID, with separate file storage and restricted API access.
* **Browser sandbox (Chrome, Safari)**: each tab is a separate process.
* **Docker / LXC**: containerization for controlled environments.

👉 *Goal:* if the application is compromised, the damage remains limited.

---

### 6. Input validation

“**All input is evil**”—this is the first rule of secure coding.

**What is input?**

* A form, query parameter, cookie, JSON, header, file, or API response from another service.

**The right approach:**

* Use an *allowlist* (permitted values) instead of a *blocklist*.
* Define type, length, format, and boundaries.
* In Java Spring Boot, use `@Valid`, `@Pattern`, `@Email`, `@Min`, `@NotNull`.
* Regex validation requires care—avoid complex constructions that can lead to **ReDoS** (Regular Expression Denial of Service).

---

### 7. Access and authentication

#### Certificates instead of passwords

* Use **X.509 client certificates** and **mutual TLS (mTLS)**.
* Key-based authentication eliminates the need to store passwords.
* If a certificate is stored locally, **encrypt it with a password** (e.g., a `.pfx` file).
* Store the password in a secure store, not in code.

#### Zero Trust model

* Validate every user, service, and device on every request.
* Do not trust internal networks—apply the same policies there.

---

### 8. Cryptography and secrets

| Purpose                | Recommended algorithms       | Avoid                    |
| ---------------------- | ---------------------------- | ------------------------ |
| Hashing                | SHA-256, SHA-3, BLAKE2       | MD5, SHA1                |
| Symmetric encryption   | AES-GCM, ChaCha20            | DES, RC4                 |
| Asymmetric              | RSA ≥ 2048, ECC (Curve25519) | DSA, RSA < 1024          |
| Passwords               | bcrypt, Argon2               | SHA1, PBKDF1             |

**Rules:**

* Use only established libraries (`cryptography`, `OpenSSL`, `pyca`).
* Never invent your own cryptography.
* **Do not store keys and certificates in Git.**
* Protect them with:

  * **AWS Secrets Manager**, **Azure Key Vault**, **GCP Secret Manager**;
  * **Windows DPAPI / SecureString**;
  * **Linux Keyring or GPG**.

**Windows SecureString example (C#):**

```csharp
SecureString s = new SecureString();
foreach (char c in "MySecret123") s.AppendChar(c);
```

---

### 9. Databases and access

* Do not connect to a database as `sa` or `root`.
  Use a restricted account only for the required operations.
* Always use **prepared statements**:

  ```python
  cur.execute("SELECT * FROM users WHERE name = ?", (user,))
  ```
* Never build SQL by concatenation.
* Watch out for **UTF-8 encodings** and URL encoding that can bypass filters.

---

### 10. Dependency vulnerabilities

Even safe code can become vulnerable if its libraries are compromised.

**Examples:**

* `event-stream` in npm;
* `log4j` (Log4Shell);
* malicious packages in PyPI.

**Prevention:**

* Scan with `pip-audit`, `safety`, `npm audit`, and `dependabot`.
* Pin versions (`requirements.txt`, `package-lock.json`).
* Use trusted mirrors.

---

### 11. Cloud security model (AWS / Azure)

**Principle:**

> “Everything is denied unless explicitly allowed.”

* AWS IAM Policies and Azure RBAC define access to resources.
* Use least privilege: instead of `AdministratorAccess`, grant only `s3:GetObject`.
* Create separate roles for different environments (dev/test/prod).
* Security Groups and Network ACLs provide additional protection layers.

---

## 🔍 Part III — Security testing and verification

### Security Testing

* **SAST (Static Analysis Security Testing)** — analyze code without executing it (e.g., Bandit, SonarQube).
* **DAST (Dynamic Analysis Security Testing)** — test a running application (e.g., OWASP ZAP).
* **IAST / Fuzzing** — find vulnerabilities at runtime using random inputs.
* **Dependency scanning** — search dependencies for known vulnerabilities.

### Security Code Review

* Check for SQL Injection, XSS, command execution, and unvalidated inputs.
* Check logic and error handling.
* Review cryptographic practices and API usage.

---

## 🧱 Part IV — Secure Deployment & Privacy

### Secure Installation

* Use minimum permissions for installation scripts.
* Verify package hashes and signatures.
* Automatically create secure directories and keys on first launch.

### Privacy by Design

* Minimize collected personal data;
* Define clear access and retention rules;
* Allow deletion at the user's request;
* Be transparent about data processing (GDPR compliance).

---

## 💡 Part V — Summary and good practices

| Good practice                         | Goal                                      |
| ------------------------------------- | ----------------------------------------- |
| Validate all inputs                   | Prevent XSS, SQLi, RCE                    |
| Separate permissions and resources   | Minimize damage                           |
| Use strong cryptography               | Confidentiality and integrity             |
| Monitor dependencies                  | Protect against supply-chain attacks      |
| Use sandboxing and containers         | Isolate and limit damage                  |
| Apply Zero Trust                      | Continuously verify access                |
| Automate security                     | Continuous control in CI/CD               |

---

## 🏁 Conclusion

Secure coding is not a set of rules, but a **way of thinking**.
It requires understanding, a security culture, and persistence.

> “Code is not secure because no one has attacked it—it is secure because they will fail when they do.”

---

### 📚 Recommended reading

* *Writing Secure Code* — Michael Howard & David LeBlanc (Microsoft Press)
* OWASP Secure Coding Practices Checklist
* NIST SP 800-53 & SP 800-218 (SSDF)
* Microsoft SDL
* Google Cloud & AWS Well-Architected Security Frameworks

---

© 2025 Burgas State University, Prof. Dr. Asen Zlatarov
Permitted for academic use with attribution.
Commercial use prohibited.
