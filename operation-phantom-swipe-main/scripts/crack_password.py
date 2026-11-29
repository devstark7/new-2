#!/usr/bin/env python3
"""
crack_password.py
Simulated dictionary attack against the password-protected evidence
folder (evidence/password_protected/vault.zip), for Assignment 1 /
Sub-Problem 4 (Cryptography Component).

This mirrors what a tool like John the Ripper or hashcat would do,
using Python's built-in zipfile module for a self-contained demo that
runs without external cracking tools.

Usage:
    python3 crack_password.py
"""

import zipfile
import time
import os

ZIP_PATH = os.path.join(
    os.path.dirname(__file__), "..", "evidence", "password_protected", "vault.zip"
)
WORDLIST_PATH = os.path.join(os.path.dirname(__file__), "wordlist.txt")


def try_password(zf: zipfile.ZipFile, password: str) -> bool:
    try:
        zf.setpassword(password.encode())
        # testzip() reads all entries to verify the password/CRC
        zf.read(zf.namelist()[0])
        return True
    except (RuntimeError, zipfile.BadZipFile):
        return False


def main():
    print(f"Target: {ZIP_PATH}")
    print(f"Wordlist: {WORDLIST_PATH}\n")

    with open(WORDLIST_PATH) as f:
        candidates = [line.strip() for line in f if line.strip()]

    start = time.time()
    with zipfile.ZipFile(ZIP_PATH) as zf:
        for i, pw in enumerate(candidates, 1):
            print(f"[{i}/{len(candidates)}] Trying: {pw!r} ... ", end="")
            if try_password(zf, pw):
                elapsed = time.time() - start
                print("SUCCESS")
                print(f"\nPassword found: {pw!r}")
                print(f"Attempts: {i}  Time elapsed: {elapsed:.3f}s")
                return
            print("failed")

    print("\nPassword not found in wordlist.")


if __name__ == "__main__":
    main()
