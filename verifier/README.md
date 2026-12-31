# ATHENA Dossier Verifier (Standalone Offline Ed25519 Check)

A minimal, zero-dependency reference script to independently verify exported **ATHENA for macOS** signed audit dossiers (`SHA-256` + `Ed25519`, RFC 8032) completely offline on any machine.

Why this exists: an audit trail should remain verifiable even without opening the original application.

## What This Verifies
1. Recomputes the `SHA-256` digest of the exported dossier payload.
2. Verifies the standard `Ed25519` signature against the embedded public key using `openssl` (or Python `cryptography`).

## Usage
```bash
python3 verify_dossier.py path/to/dossier_manifest.json path/to/signature.sig path/to/public_key.pem
```

## Security & Scope
- Runs 100% offline with zero network calls.
- Verifies cryptographic integrity only (whether the exported file was modified after signing). It is not legal, tax, or accounting advice.

## Links
- Mac App Store: https://apps.apple.com/app/id6830319936
- Support & Documentation: https://kampatient.github.io/athena-support/
- Contact: athena.project.partners@gmail.com
