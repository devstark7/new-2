# Scripts

- `generate_hashes.py` — Computes SHA-256 hashes for all acquired evidence
  files and writes them to `chain_of_custody/hash_values.txt`.
  Run: `python3 generate_hashes.py > ../chain_of_custody/hash_values.txt`

- `crack_password.py` — Simulated dictionary attack against
  `evidence/password_protected/vault.zip` using `wordlist.txt`.
  Run: `python3 crack_password.py`

- `wordlist.txt` — Candidate password list used by `crack_password.py`.
