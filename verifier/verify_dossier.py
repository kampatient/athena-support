#!/usr/bin/env python3
"""Minimal standalone offline SHA-256 + Ed25519 verifier for exported ATHENA dossiers.

Uses only Python standard library + system OpenSSL (zero external dependencies, zero network).
"""
import hashlib
import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: python3 verify_dossier.py <payload_file> <signature_file> <public_key_pem>")
        return 2

    payload_path, sig_path, pubkey_path = [Path(p) for p in sys.argv[1:4]]
    for p in (payload_path, sig_path, pubkey_path):
        if not p.is_file():
            print(f"ERROR: File not found: {p}")
            return 1

    sha256 = hashlib.sha256(payload_path.read_bytes()).hexdigest()
    print(f"Payload SHA-256: {sha256}")

    res = subprocess.run(
        [
            "openssl", "pkeyutl", "-verify",
            "-pubin", "-inkey", str(pubkey_path),
            "-rawin",
            "-in", str(payload_path),
            "-sigfile", str(sig_path),
        ],
        capture_output=True,
        text=True,
    )
    if res.returncode == 0:
        print("VERIFIED: Ed25519 signature is valid and payload is unmodified.")
        return 0
    print(f"FAILED: Signature verification failed ({res.stderr.strip() or 'mismatch'}).")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
