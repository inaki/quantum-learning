# Post-Quantum Cryptography for App Developers

## The Threat

Shor's algorithm (running on a sufficiently powerful quantum computer) can break:
- RSA
- Elliptic Curve Cryptography (ECC)
- Diffie-Hellman

This affects **every app** that uses TLS, JWT, SSH, code signing, etc.

## NIST Post-Quantum Standards (2024)

NIST has standardized several algorithms:

| Algorithm     | Type          | Use Case                    | Status     |
|---------------|---------------|-----------------------------|------------|
| ML-KEM        | Key Encapsulation | TLS, VPN                    | Standardized |
| ML-DSA        | Digital Signature | Code signing, authentication | Standardized |
| SLH-DSA       | Digital Signature | Backup / high security      | Standardized |

## What App Developers Should Do Now

1. **Inventory** all places where you use cryptography
2. **Prioritize** long-lived sensitive data (health records, financial, identity)
3. **Start testing** hybrid classical + post-quantum schemes
4. **Monitor** libraries: OpenSSL 3.2+, BoringSSL, libsodium

## Useful Libraries

- **liboqs** + **oqsprovider** for OpenSSL
- **cirq** (Google) has some post-quantum tools
- **PQClean** (clean implementations)

## Timeline

- **Now**: Start migrating sensitive systems
- **2025-2027**: Hybrid deployments become common
- **2030+**: Full post-quantum migration expected

## Recommended Reading

- NIST Post-Quantum Cryptography Project
- "Quantum Computing and Cryptography" papers on arXiv
- Cloudflare and Google blog posts on their hybrid TLS experiments

This topic is one of the most actionable areas for app developers today.